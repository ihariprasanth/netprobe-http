"""Offline deterministic unit & loopback integration tests for netprobe-http v2.0."""

from __future__ import annotations

import http.server
import socket
import struct
import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from netprobe.cli import _parse_ports
from netprobe.dns_wire import build_query, decode_name, encode_qname, parse_response, query_dns
from netprobe.probes import grade_tls_posture, probe_http, probe_http_many, scan_tcp_ports


def _build_synthetic_a_response(txid: int, domain: str, ipv4: str, ttl: int = 120) -> bytes:
    header = struct.pack("!HHHHHH", txid, 0x8180, 1, 1, 0, 0)
    qname = encode_qname(domain)
    question = qname + struct.pack("!HH", 1, 1)
    # Answer uses RFC 1035 compression pointer to offset 12 (start of qname)
    answer = b"\xC0\x0C" + struct.pack("!HHIH", 1, 1, ttl, 4) + socket.inet_aton(ipv4)
    return header + question + answer


class _QuietHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        body = b"hello netprobe"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        return


class TestDnsWireFormat(unittest.TestCase):
    def test_encode_qname_and_decode_roundtrip(self) -> None:
        encoded = encode_qname("api.example.com.")
        self.assertEqual(encoded, b"\x03api\x07example\x03com\x00")
        name, next_off = decode_name(encoded, 0)
        self.assertEqual(name, "api.example.com")
        self.assertEqual(next_off, len(encoded))

    def test_invalid_domain_rejected(self) -> None:
        with self.assertRaises(ValueError):
            encode_qname("")
        with self.assertRaises(ValueError):
            encode_qname("a" * 64 + ".com")

    def test_build_and_parse_compressed_a_response(self) -> None:
        txid, query = build_query("example.com", qtype="A", txid=0x1234)
        self.assertEqual(txid, 0x1234)
        self.assertEqual(struct.unpack("!H", query[:2])[0], 0x1234)

        resp_bytes = _build_synthetic_a_response(txid, "example.com", "93.184.216.34", ttl=300)
        resp = parse_response(resp_bytes)
        self.assertEqual(resp.txid, 0x1234)
        self.assertEqual(resp.rcode, 0)
        self.assertEqual(len(resp.answers), 1)
        self.assertEqual(resp.answers[0].name, "example.com")
        self.assertEqual(resp.answers[0].rtype, "A")
        self.assertEqual(resp.answers[0].value, "93.184.216.34")
        self.assertEqual(resp.answers[0].ttl, 300)

    def test_pointer_loop_raises(self) -> None:
        bad = struct.pack("!HHHHHH", 1, 0x8180, 1, 0, 0, 0) + b"\xC0\x0C"
        with self.assertRaises(ValueError):
            parse_response(bad)

    def test_udp_loopback_dns_query(self) -> None:
        srv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        srv.bind(("127.0.0.1", 0))
        port = srv.getsockname()[1]

        def serve_once() -> None:
            data, addr = srv.recvfrom(2048)
            txid = struct.unpack("!H", data[:2])[0]
            srv.sendto(_build_synthetic_a_response(txid, "local.test", "127.0.0.42", 60), addr)
            srv.close()

        thread = threading.Thread(target=serve_once, daemon=True)
        thread.start()

        res = query_dns("local.test", qtype="A", server="127.0.0.1", port=port, timeout=2.0)
        thread.join(timeout=2.0)
        self.assertEqual(res["answers"][0]["value"], "127.0.0.42")
        self.assertGreaterEqual(res["latency_ms"], 0.0)


class TestProbes(unittest.TestCase):
    def test_parse_ports(self) -> None:
        self.assertEqual(_parse_ports("443, 80, 8000-8002"), [80, 443, 8000, 8001, 8002])

    def test_tls_posture_grader(self) -> None:
        strong = grade_tls_posture({"protocol": "TLSv1.3", "cipher": "TLS_AES_256_GCM_SHA384", "days_remaining": 90})
        self.assertEqual(strong["grade"], "A+")
        self.assertEqual(strong["score"], 100)

        warn = grade_tls_posture({"protocol": "TLSv1.2", "cipher": "ECDHE-RSA-AES128-CBC-SHA", "days_remaining": 10})
        self.assertIn(warn["grade"], ("C", "F"))
        self.assertLess(warn["score"], 70)

        expired = grade_tls_posture({"protocol": "TLSv1.0", "cipher": "RC4-MD5", "days_remaining": -5})
        self.assertEqual(expired["grade"], "F")
        self.assertEqual(expired["score"], 0)

    def test_tcp_scan_and_http_probe_loopback(self) -> None:
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _QuietHandler)
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            scan = scan_tcp_ports("127.0.0.1", [port], timeout=2.0)
            self.assertEqual(len(scan), 1)
            self.assertTrue(scan[0]["open"])

            http_res = probe_http(f"http://127.0.0.1:{port}/health", timeout=2.0)
            self.assertEqual(http_res["status_code"], 200)
            self.assertEqual(http_res["body_bytes"], len(b"hello netprobe"))
            self.assertIn("ttfb", http_res["timings_ms"])
            self.assertIn("download", http_res["timings_ms"])
            self.assertEqual(len(http_res["waterfall"]), 5)

            batch = probe_http_many(
                [f"http://127.0.0.1:{port}/a", f"http://127.0.0.1:{port}/b"],
                timeout=2.0,
                concurrency=2,
            )
            self.assertEqual(batch["count"], 2)
            self.assertTrue(all(r["ok"] for r in batch["results"]))
            self.assertGreaterEqual(batch["speedup_factor"], 0.1)
        finally:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
