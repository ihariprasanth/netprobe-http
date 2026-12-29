"""Command-line interface for netprobe-http v2.0."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List

from .dns_wire import query_dns
from .probes import inspect_tls, probe_http, probe_http_many, scan_tcp_ports


def _parse_ports(spec: str) -> List[int]:
    ports: List[int] = []
    for part in spec.split(","):
        token = part.strip()
        if not token:
            continue
        if "-" in token:
            start_s, end_s = token.split("-", 1)
            start, end = int(start_s), int(end_s)
            if start > end:
                raise ValueError(f"Invalid port range: {token}")
            ports.extend(range(start, end + 1))
        else:
            ports.append(int(token))
    return sorted(set(ports))


def _emit(data: object, out_path: str | None) -> None:
    text = json.dumps(data, indent=2)
    if out_path:
        Path(out_path).write_text(text + "\n", encoding="utf-8")
    print(text)


def build_parser() -> argparse.ArgumentParser:
    default_dns = os.getenv("NETPROBE_DNS_SERVER", "8.8.8.8")
    default_timeout = float(os.getenv("NETPROBE_TIMEOUT_SEC", "3.0"))

    parser = argparse.ArgumentParser(
        prog="netprobe",
        description="Zero-dependency DNS wire-format, TCP, TLS posture, and HTTP/1.1 waterfall CLI.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_dns = sub.add_parser("dns", help="Send a raw RFC 1035 UDP DNS query")
    p_dns.add_argument("domain")
    p_dns.add_argument("--type", default="A", help="A, AAAA, CNAME, NS, MX, TXT, PTR")
    p_dns.add_argument("--server", default=default_dns)
    p_dns.add_argument("--port", type=int, default=53)
    p_dns.add_argument("--timeout", type=float, default=default_timeout)
    p_dns.add_argument("--out", help="Write JSON output to file")

    p_tcp = sub.add_parser("tcp", help="Concurrently probe TCP ports")
    p_tcp.add_argument("host")
    p_tcp.add_argument("--ports", default="80,443", help="Comma list or ranges, e.g. 22,80,8000-8005")
    p_tcp.add_argument("--timeout", type=float, default=2.0)
    p_tcp.add_argument("--concurrency", type=int, default=32)
    p_tcp.add_argument("--out")

    p_tls = sub.add_parser("tls", help="Inspect TLS certificate, expiry, and posture grade")
    p_tls.add_argument("host")
    p_tls.add_argument("--port", type=int, default=443)
    p_tls.add_argument("--timeout", type=float, default=5.0)
    p_tls.add_argument("--out")

    p_http = sub.add_parser("http", help="Measure HTTP/1.1 waterfall phase timings over raw sockets")
    p_http.add_argument("url")
    p_http.add_argument("--timeout", type=float, default=5.0)
    p_http.add_argument("--out")

    p_batch = sub.add_parser("batch", help="Concurrently probe multiple HTTP/HTTPS URLs")
    p_batch.add_argument("urls", nargs="+")
    p_batch.add_argument("--concurrency", type=int, default=4)
    p_batch.add_argument("--timeout", type=float, default=5.0)
    p_batch.add_argument("--out")

    return parser


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "dns":
            res = query_dns(args.domain, qtype=args.type, server=args.server, port=args.port, timeout=args.timeout)
        elif args.command == "tcp":
            ports = _parse_ports(args.ports)
            res = {"host": args.host, "results": scan_tcp_ports(args.host, ports, args.timeout, args.concurrency)}
        elif args.command == "tls":
            res = inspect_tls(args.host, port=args.port, timeout=args.timeout)
        elif args.command == "http":
            res = probe_http(args.url, timeout=args.timeout)
        elif args.command == "batch":
            res = probe_http_many(args.urls, timeout=args.timeout, concurrency=args.concurrency)
        else:
            raise ValueError(f"Unknown command: {args.command}")
        _emit(res, args.out)
        return 0
    except Exception as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
