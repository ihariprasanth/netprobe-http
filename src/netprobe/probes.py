"""TCP connectivity probing, TLS certificate inspection, and raw HTTP/1.1 timing."""

from __future__ import annotations

import asyncio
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
            reader, writer = await asyncio.wait_for(conn, timeout=timeout)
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


def inspect_tls(host: str, port: int = 443, timeout: float = 5.0) -> dict:
    """Connect over TLS and extract protocol, cipher, SANs, and certificate expiry."""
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
            return {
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


def _read_http_response(sock: socket.socket) -> tuple[str, int, Dict[str, str], int]:
    """Read HTTP status line, headers, and total body byte length."""
    chunks: List[bytes] = []
    first_byte_at: float | None = None
    while True:
        chunk = sock.recv(4096)
        if not chunk:
            break
        if first_byte_at is None:
            first_byte_at = time.perf_counter()
        chunks.append(chunk)
        if sum(len(c) for c in chunks) > 1_048_576:
            break
    data = b"".join(chunks)
    if b"\r\n\r\n" not in data:
        raise ValueError("Malformed HTTP response (missing header terminator)")
    head, body = data.split(b"\r\n\r\n", 1)
    lines = head.decode("iso-8859-1", errors="replace").split("\r\n")
    status_line = lines[0]
    parts = status_line.split(" ", 2)
    status_code = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 0
    headers: Dict[str, str] = {}
    for line in lines[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            headers[k.strip().lower()] = v.strip()
    return status_line, status_code, headers, len(body)


def probe_http(url: str, timeout: float = 5.0) -> dict:
    """Measure DNS, TCP, TLS, TTFB, and total HTTP/1.1 GET timing over raw sockets."""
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
                f"User-Agent: netprobe-http/1.0\r\n"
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

    return {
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
            "total": round((t_done - t0) * 1000, 2),
        },
    }
