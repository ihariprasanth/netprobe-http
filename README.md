# netprobe-http v2.0

A zero-dependency Python networking toolkit built on raw sockets and stdlib `asyncio` — implementing an **RFC 1035 DNS wire-format encoder/decoder**, concurrent **TCP port scanner**, deterministic **TLS posture grader (RFC 8996)**, and **concurrent HTTP/1.1 timing waterfall prober** with an interactive web inspector.

**Live Network Lab:** https://ihariprasanth.github.io/netprobe-http/

## What's New in v2.0

- **Concurrent HTTP batch prober (`netprobe batch` / `probe_http_many`)**: probes multiple URLs concurrently and reports wall-clock time, sum of individual latencies, and real speedup factor.
- **HAR-like waterfall spans** (`build_waterfall_entry`): splits raw socket timings into `dns`, `tcp_connect`, `tls_handshake`, `ttfb`, and `download`.
- **Deterministic TLS posture grader (`grade_tls_posture`)**: scores TLS protocol version (`TLSv1.3` vs `1.2` vs deprecated RFC 8996 versions), weak/legacy CBC ciphers, and certificate expiry thresholds (`A+` through `F`).
- **Reproducible loopback benchmark** (`scripts/run_local_bench.py`) using real `127.0.0.1` TCP sockets across 8 simulated endpoint latencies (zero fabricated external targets).
- **Interactive RFC 1035 DNS Wire-Format Packet Inspector & TLS Posture Grader** in `docs/` with dark Teal/Steel-Blue SVG charts.

## Architecture

```mermaid
flowchart LR
  CLI[netprobe CLI<br/>dns / tcp / tls / http / batch] --> DNS[dns_wire.py<br/>RFC 1035 Encoder/Decoder]
  CLI --> TCP[probes.scan_tcp_ports<br/>asyncio Semaphore]
  CLI --> TLS[probes.inspect_tls<br/>+ grade_tls_posture]
  CLI --> HTTP[probes.probe_http / probe_http_many<br/>Raw Socket Waterfall]
  HTTP --> JSON[data/results/http_waterfall.json]
  JSON --> VIZ[scripts/generate_charts.py -> SVGs + docs/]
```

## Real Loopback Concurrency Benchmark (8 Endpoints, 127.0.0.1)

| Concurrency | Wall Time (ms) | Sum of URL Times (ms) | Real Speedup |
|---:|---:|---:|---:|
| `1` | 301.88 | 299.04 | 0.99× |
| `2` | 150.78 | 277.72 | 1.84× |
| `4` | 90.83 | 281.60 | 3.10× |
| `8` | **70.92** | 299.90 | **4.23×** |

Speedup caps near `4.23×` because the slowest single endpoint delay is `62 ms` (Amdahl-like critical path bound).

## Charts

![HTTP/1.1 Loopback Timing Waterfall](docs/charts/http_waterfall.svg)
![Concurrent Batch Speedup](docs/charts/concurrency_speedup.svg)
![RFC 1035 DNS Packet Layout](docs/charts/dns_packet_layout.svg)

## Install, Test & Reproduce

```bash
pip install -e .
python -m unittest discover -s tests -v
python scripts/run_local_bench.py
python scripts/generate_charts.py --input data/results/http_waterfall.json --out-dir docs/charts --data-js docs/data.js

# CLI examples
netprobe dns example.com --type A
netprobe tcp 127.0.0.1 --ports 80,443,8000-8005
netprobe tls github.com
netprobe batch http://127.0.0.1:8000/a http://127.0.0.1:8000/b --concurrency 4
```

## Limitations

- HTTP prober currently uses HTTP/1.1 (`Connection: close`); HTTP/2 multiplexing and keep-alive reuse are open contributor tasks.
- DNS client uses UDP port 53 without EDNS0/TCP fallback for truncated (`TC=1`) responses yet.
- Static GitHub Pages inspector simulates RFC 1035 packet framing and TLS grading client-side because browsers cannot open raw UDP/TCP sockets.

## Open to Contributors

[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/ihariprasanth/netprobe-http/pulls) [![Good First Issues](https://img.shields.io/github/issues/ihariprasanth/netprobe-http/good%20first%20issue)](https://github.com/ihariprasanth/netprobe-http/issues) [![Open Issues](https://img.shields.io/github/issues/ihariprasanth/netprobe-http)](https://github.com/ihariprasanth/netprobe-http/issues)

Collaborators and open-source contributors are welcome! Check [CONTRIBUTING.md](CONTRIBUTING.md) for setup, tests, and open ideas — or [open a feature idea issue](https://github.com/ihariprasanth/netprobe-http/issues/new/choose) to claim a task.

## License

MIT License
