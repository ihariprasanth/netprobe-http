"""TCP connectivity probing, TLS certificate inspection/grading, and raw HTTP/1.1 timing."""

from __future__ import annotations

import asyncio
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import socket
import ssl
import time
from typing import Dict, Iterable, List
from urllib.parse import urlparse


async def _probe_single_port(host: str, port: int, timeout: float, sem: asyncio.Semaphore) -> dict:
    async with sem:
        start = time.perf_counter()
        try:
            conn = asyncio.open_connection(host, port)
            _reader, writer = await asyncio.wait_for(conn, timeout=timeout)
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            writer.close()
            await writer.wait_closed()
            return {"host": host, "port": port, "open": True, "latency_ms": latency_ms, "error": None}
        except Exception as exc:
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            return {"host": host, "port": port, "open": False, "latency_ms": latency_ms, "error": str(exc)}


def scan_tcp_ports(host: str, ports: Iterable[int], timeout: float = 2.0, concurrency: int = 32) -> List[dict]:
    """Concurrently probe TCP ports on a host using asyncio."""
    port_list = list(ports)
    for p in port_list:
        if p < 1 or p > 65535:
            raise ValueError(f"Port out of range: {p}")

    async def _runner() -> List[dict]:
        sem = asyncio.Semaphore(max(1, concurrency))
        tasks = [_probe_single_port(host, p, timeout, sem) for p in port_list]
        return await asyncio.gather(*tasks)

    return asyncio.run(_runner())


def grade_tls_posture(tls_info: dict) -> dict:
    """Deterministically grade a TLS inspection result (RFC 8996 protocol + cipher + expiry checks)."""
    score = 100
    findings: List[str] = []

    proto = (tls_info.get("protocol") or "").upper()
    if proto == "TLSV1.3":
        findings.append("Modern TLS 1.3 negotiated.")
    elif proto == "TLSV1.2":
        score -= 10
        findings.append("TLS 1.2 negotiated; TLS 1.3 is preferred for 1-RTT handshakes and stricter ciphers.")
    elif proto in ("TLSV1.1", "TLSV1.0", "TLSV1", "SSLV3"):
        score -= 55
        findings.append(f"Deprecated protocol {proto} detected (RFC 8996).")
    else:
        score -= 25
        findings.append(f"Unrecognized or missing TLS protocol: {proto or 'none'}.")

    cipher = (tls_info.get("cipher") or "").upper()
    weak_tokens = ("RC4", "DES", "3DES", "MD5", "NULL", "EXPORT", "ANON")
    if any(tok in cipher for tok in weak_tokens):
        score -= 35
        findings.append(f"Weak cipher suite indicator detected: {cipher}.")
    elif "CBC" in cipher and proto != "TLSV1.3":
        score -= 15
        findings.append(f"Legacy CBC-mode cipher suite: {cipher}; prefer AEAD (GCM/ChaCha20-Poly1305).")
    elif cipher:
        findings.append(f"AEAD-compatible cipher reported: {cipher}.")

    days = tls_info.get("days_remaining")
    if days is not None:
        if days < 0:
            score -= 60
            findings.append(f"Certificate expired {abs(days)} day(s) ago.")
        elif days < 14:
            score -= 25
            findings.append(f"Certificate expires soon ({days} day(s) remaining).")
        elif days < 30:
            score -= 10
            findings.append(f"Certificate renewal recommended ({days} day(s) remaining).")
        else:
            findings.append(f"Certificate validity healthy ({days} day(s) remaining).")

    score = max(0, min(100, score))
    if score >= 95:
        grade = "A+"
    elif score >= 85:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"

    return {"grade": grade, "score": score, "findings": findings}


def inspect_tls(host: str, port: int = 443, timeout: float = 5.0) -> dict:
    """Connect over TLS and extract protocol, cipher, SANs, expiry, and posture grade."""
    context = ssl.create_default_context()
    start = time.perf_counter()
    with socket.create_connection((host, port), timeout=timeout) as raw_sock:
        with context.wrap_socket(raw_sock, server_hostname=host) as tls_sock:
            handshake_ms = round((time.perf_counter() - start) * 1000, 2)
            cert = tls_sock.getpeercert()
            not_after_raw = cert.get("notAfter") if cert else None
            days_remaining = None
            if not_after_raw:
                expires = dt.datetime.strptime(not_after_raw, "%b %d %H:%M:%S %Y %Z").replace(
                    tzinfo=dt.timezone.utc
                )
                days_remaining = (expires - dt.datetime.now(dt.timezone.utc)).days

            subject = dict(item[0] for item in cert.get("subject", ())) if cert else {}
            issuer = dict(item[0] for item in cert.get("issuer", ())) if cert else {}
            sans = [entry[1] for entry in cert.get("subjectAltName", ()) if entry[0] == "DNS"] if cert else []
            info = {
                "host": host,
                "port": port,
                "protocol": tls_sock.version(),
                "cipher": tls_sock.cipher()[0] if tls_sock.cipher() else None,
                "handshake_ms": handshake_ms,
                "subject_cn": subject.get("commonName"),
                "issuer_org": issuer.get("organizationName"),
                "not_after": not_after_raw,
                "days_remaining": days_remaining,
                "san_count": len(sans),
                "sans": sans[:20],
            }
            info["posture"] = grade_tls_posture(info)
            return info


def build_waterfall_entry(probe_result: dict) -> List[dict]:
    """Convert raw phase timings into HAR-like sequential waterfall spans."""
    t = probe_result["timings_ms"]
    cursor = 0.0
    spans: List[dict] = []
    for phase in ("dns", "tcp_connect", "tls_handshake", "ttfb", "download"):
        dur = float(t.get(phase, 0.0))
        spans.append(
            {
                "phase": phase,
                "start_ms": round(cursor, 2),
                "duration_ms": round(dur, 2),
            }
        )
        cursor += dur
    return spans


def probe_http(url: str, timeout: float = 5.0) -> dict:
    """Measure DNS, TCP, TLS, TTFB, download, and total HTTP/1.1 GET timing over raw sockets."""
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("URL must start with http:// or https:// and include a hostname")

    host = parsed.hostname
    use_tls = parsed.scheme == "https"
    port = parsed.port or (443 if use_tls else 80)
    path = parsed.path or "/"
    if parsed.query:
        path = f"{path}?{parsed.query}"
    host_header = host if (port == 80 and not use_tls) or (port == 443 and use_tls) else f"{host}:{port}"

    t0 = time.perf_counter()
    addr_info = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    ip = addr_info[0][4][0]
    t_dns = time.perf_counter()

    with socket.create_connection((ip, port), timeout=timeout) as raw_sock:
        raw_sock.settimeout(timeout)
        t_tcp = time.perf_counter()

        sock: socket.socket = raw_sock
        t_tls = t_tcp
        tls_version = None
        if use_tls:
            ctx = ssl.create_default_context()
            sock = ctx.wrap_socket(raw_sock, server_hostname=host)
            t_tls = time.perf_counter()
            tls_version = sock.version()

        try:
            req = (
                f"GET {path} HTTP/1.1\r\n"
                f"Host: {host_header}\r\n"
                f"User-Agent: netprobe-http/2.0\r\n"
                f"Accept: */*\r\n"
                f"Connection: close\r\n\r\n"
            ).encode("ascii")
            t_req = time.perf_counter()
            sock.sendall(req)

            first = sock.recv(4096)
            t_first = time.perf_counter()
            chunks = [first] if first else []
            total_len = len(first)
            while first and total_len < 1_048_576:
                more = sock.recv(4096)
                if not more:
                    break
                chunks.append(more)
                total_len += len(more)
            t_done = time.perf_counter()
        finally:
            if use_tls:
                sock.close()

    data = b"".join(chunks)
    if b"\r\n\r\n" not in data:
        raise ValueError("Malformed HTTP response (missing header terminator)")
    head, body = data.split(b"\r\n\r\n", 1)
    lines = head.decode("iso-8859-1", errors="replace").split("\r\n")
    status_line = lines[0]
    parts = status_line.split(" ", 2)
    status_code = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 0
    headers = {}
    for line in lines[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            headers[k.strip().lower()] = v.strip()

    res = {
        "url": url,
        "resolved_ip": ip,
        "tls_version": tls_version,
        "status_line": status_line,
        "status_code": status_code,
        "body_bytes": len(body),
        "content_type": headers.get("content-type"),
        "server": headers.get("server"),
        "timings_ms": {
            "dns": round((t_dns - t0) * 1000, 2),
            "tcp_connect": round((t_tcp - t_dns) * 1000, 2),
            "tls_handshake": round((t_tls - t_tcp) * 1000, 2) if use_tls else 0.0,
            "ttfb": round((t_first - t_req) * 1000, 2),
            "download": round((t_done - t_first) * 1000, 2),
            "total": round((t_done - t0) * 1000, 2),
        },
    }
    res["waterfall"] = build_waterfall_entry(res)
    return res


def probe_http_many(urls: Iterable[str], timeout: float = 5.0, concurrency: int = 8) -> dict:
    """Concurrently benchmark multiple URLs and return wall time + speedup summary."""
    url_list = list(urls)
    if not url_list:
        raise ValueError("Provide at least one URL for batch probing")
    workers = max(1, min(int(concurrency), len(url_list)))

    def _safe_probe(u: str) -> dict:
        try:
            r = probe_http(u, timeout=timeout)
            r["ok"] = True
            return r
        except Exception as exc:
            return {"url": u, "ok": False, "error": str(exc), "timings_ms": {"total": 0.0}}

    t0 = time.perf_counter()
    if workers == 1:
        results = [_safe_probe(u) for u in url_list]
    else:
        with ThreadPoolExecutor(max_workers=workers) as ex:
            results = list(ex.map(_safe_probe, url_list))
    wall_ms = round((time.perf_counter() - t0) * 1000, 2)
    sum_ms = round(sum(float(r["timings_ms"].get("total", 0.0)) for r in results), 2)
    speedup = round(sum_ms / wall_ms, 2) if wall_ms > 0 else 1.0

    return {
        "concurrency": workers,
        "count": len(url_list),
        "wall_ms": wall_ms,
        "sum_url_ms": sum_ms,
        "speedup_factor": speedup,
        "results": results,
    }
