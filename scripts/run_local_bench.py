"""Run a reproducible local loopback HTTP waterfall & concurrency benchmark."""

from __future__ import annotations

import http.server
import json
from pathlib import Path
import sys
import threading
import time
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from netprobe.dns_wire import build_query
from netprobe.probes import probe_http_many

ENDPOINTS = [
    ("/api/auth", 12, 512),
    ("/api/profile", 28, 1024),
    ("/api/catalog", 45, 4096),
    ("/api/search", 62, 6144),
    ("/api/cart", 18, 768),
    ("/api/pricing", 34, 2048),
    ("/api/recommendations", 52, 8192),
    ("/api/health", 8, 128),
]


class _LatencyHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)
        delay_ms = float(qs.get("delay_ms", ["10"])[0])
        size_b = int(qs.get("bytes", ["256"])[0])
        time.sleep(max(0.0, delay_ms / 1000.0))
        body = (b"N" * max(1, min(size_b, 65536)))
        self.send_response(200)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Server", "netprobe-loopback/2.0")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        return


def main() -> None:
    out_path = Path("data/results/http_waterfall.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _LatencyHandler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        urls = [
            f"http://127.0.0.1:{port}{path}?delay_ms={delay}&bytes={sz}"
            for path, delay, sz in ENDPOINTS
        ]
        runs = []
        for conc in (1, 2, 4, 8):
            res = probe_http_many(urls, timeout=5.0, concurrency=conc)
            # Clean query labels for readability in charts
            for item, (ep, delay, sz) in zip(res["results"], ENDPOINTS):
                item["label"] = ep
                item["target_delay_ms"] = delay
                item["target_bytes"] = sz
            runs.append(res)
    finally:
        srv.shutdown()
        srv.server_close()

    _txid, sample_dns = build_query("api.github.com", qtype="A", txid=0x4E50)
    payload = {
        "benchmark": "local_loopback_http_waterfall",
        "note": "All timings measured over real 127.0.0.1 TCP sockets (zero external targets).",
        "endpoint_count": len(ENDPOINTS),
        "runs": runs,
        "sample_dns_packet_hex": sample_dns.hex(),
        "sample_dns_domain": "api.github.com",
    }
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    for r in runs:
        print(f"concurrency={r['concurrency']} wall_ms={r['wall_ms']} sum_url_ms={r['sum_url_ms']} speedup={r['speedup_factor']}x")
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()
