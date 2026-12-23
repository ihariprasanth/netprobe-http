# netprobe-http

A zero-dependency Python CLI for low-level networking diagnostics: raw **RFC 1035 DNS wire-format queries**, concurrent **asyncio TCP port probing**, **TLS certificate expiry inspection**, and **HTTP/1.1 phase timing breakdown** (`dns`, `tcp_connect`, `tls_handshake`, `ttfb`, `total`) over raw sockets.

## Problem

High-level HTTP clients hide where latency or failures actually happen. When debugging a slow endpoint, DNS issues, blocked ports, expiring certificates, and server TTFB look identical from the outside. `netprobe-http` isolates each layer cleanly with zero external runtime dependencies.

## Architecture

```mermaid
flowchart LR
    CLI["netprobe CLI (argparse)"] --> DNS["dns_wire.py<br/>RFC 1035 UDP encoder/decoder"]
    CLI --> TCP["probes.py<br/>asyncio TCP scanner"]
    CLI --> TLS["probes.py<br/>ssl certificate inspector"]
    CLI --> HTTP["probes.py<br/>raw socket HTTP/1.1 timer"]
    DNS --> OUT["Structured JSON Report"]
    TCP --> OUT
    TLS --> OUT
    HTTP --> OUT
```

## Features

- **Raw DNS Wire-Format Client**: Encodes length-prefixed labels and parses `A`, `AAAA`, `CNAME`, `NS`, `PTR`, `MX`, and `TXT` responses including RFC 1035 compression pointers (`0xC0`) with loop detection.
- **Concurrent TCP Probe**: Uses `asyncio.Semaphore` bounded concurrency to probe port lists and ranges (e.g., `22,80,443,8000-8010`).
- **TLS Certificate Inspector**: Extracts TLS version, cipher suite, issuer, SAN DNS entries, and days remaining before expiry.
- **HTTP/1.1 Timing Probe**: Separates DNS lookup, TCP handshake, TLS handshake, TTFB, and total transfer duration.

## Setup & Usage

Requires Python 3.10+.

```bash
pip install .
netprobe dns example.com --type A --server 8.8.8.8
netprobe tcp 127.0.0.1 --ports 80,443,8000-8005
netprobe tls example.com --port 443
netprobe http https://example.com
```

Run tests locally (offline, uses deterministic loopback sockets):

```bash
python -m unittest discover -s tests -v
```

## Deployment Note

This is a local CLI diagnostic tool — no hosted deployment is needed.

## License

MIT License — see [LICENSE](LICENSE).
