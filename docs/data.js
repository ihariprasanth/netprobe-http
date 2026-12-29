window.NETPROBE_DATA = {
  "benchmark": "local_loopback_http_waterfall",
  "note": "All timings measured over real 127.0.0.1 TCP sockets (zero external targets).",
  "endpoint_count": 8,
  "runs": [
    {
      "concurrency": 1,
      "count": 8,
      "wall_ms": 301.88,
      "sum_url_ms": 299.04,
      "speedup_factor": 0.99,
      "results": [
        {
          "url": "http://127.0.0.1:57992/api/auth?delay_ms=12&bytes=512",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 512,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.06,
            "tcp_connect": 0.75,
            "tls_handshake": 0.0,
            "ttfb": 13.47,
            "download": 0.31,
            "total": 14.6
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.06
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.06,
              "duration_ms": 0.75
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.81,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.81,
              "duration_ms": 13.47
            },
            {
              "phase": "download",
              "start_ms": 14.28,
              "duration_ms": 0.31
            }
          ],
          "ok": true,
          "label": "/api/auth",
          "target_delay_ms": 12,
          "target_bytes": 512
        },
        {
          "url": "http://127.0.0.1:57992/api/profile?delay_ms=28&bytes=1024",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 1024,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.06,
            "tcp_connect": 0.57,
            "tls_handshake": 0.0,
            "ttfb": 29.77,
            "download": 0.42,
            "total": 30.82
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.06
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.06,
              "duration_ms": 0.57
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.63,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.63,
              "duration_ms": 29.77
            },
            {
              "phase": "download",
              "start_ms": 30.4,
              "duration_ms": 0.42
            }
          ],
          "ok": true,
          "label": "/api/profile",
          "target_delay_ms": 28,
          "target_bytes": 1024
        },
        {
          "url": "http://127.0.0.1:57992/api/catalog?delay_ms=45&bytes=4096",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 4096,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.04,
            "tcp_connect": 0.54,
            "tls_handshake": 0.0,
            "ttfb": 46.39,
            "download": 0.23,
            "total": 47.2
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.04
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.04,
              "duration_ms": 0.54
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.58,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.58,
              "duration_ms": 46.39
            },
            {
              "phase": "download",
              "start_ms": 46.97,
              "duration_ms": 0.23
            }
          ],
          "ok": true,
          "label": "/api/catalog",
          "target_delay_ms": 45,
          "target_bytes": 4096
        },
        {
          "url": "http://127.0.0.1:57992/api/search?delay_ms=62&bytes=6144",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 6144,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.67,
            "tls_handshake": 0.0,
            "ttfb": 63.44,
            "download": 0.26,
            "total": 64.42
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.67
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.72,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.72,
              "duration_ms": 63.44
            },
            {
              "phase": "download",
              "start_ms": 64.16,
              "duration_ms": 0.26
            }
          ],
          "ok": true,
          "label": "/api/search",
          "target_delay_ms": 62,
          "target_bytes": 6144
        },
        {
          "url": "http://127.0.0.1:57992/api/cart?delay_ms=18&bytes=768",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 768,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.07,
            "tcp_connect": 20.54,
            "tls_handshake": 0.0,
            "ttfb": 19.52,
            "download": 0.04,
            "total": 40.18
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.07
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.07,
              "duration_ms": 20.54
            },
            {
              "phase": "tls_handshake",
              "start_ms": 20.61,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 20.61,
              "duration_ms": 19.52
            },
            {
              "phase": "download",
              "start_ms": 40.13,
              "duration_ms": 0.04
            }
          ],
          "ok": true,
          "label": "/api/cart",
          "target_delay_ms": 18,
          "target_bytes": 768
        },
        {
          "url": "http://127.0.0.1:57992/api/pricing?delay_ms=34&bytes=2048",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 2048,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.57,
            "tls_handshake": 0.0,
            "ttfb": 36.12,
            "download": 0.22,
            "total": 36.97
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.57
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.62,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.62,
              "duration_ms": 36.12
            },
            {
              "phase": "download",
              "start_ms": 36.74,
              "duration_ms": 0.22
            }
          ],
          "ok": true,
          "label": "/api/pricing",
          "target_delay_ms": 34,
          "target_bytes": 2048
        },
        {
          "url": "http://127.0.0.1:57992/api/recommendations?delay_ms=52&bytes=8192",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 8192,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.56,
            "tls_handshake": 0.0,
            "ttfb": 53.84,
            "download": 0.08,
            "total": 54.54
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.56
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.61,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.61,
              "duration_ms": 53.84
            },
            {
              "phase": "download",
              "start_ms": 54.45,
              "duration_ms": 0.08
            }
          ],
          "ok": true,
          "label": "/api/recommendations",
          "target_delay_ms": 52,
          "target_bytes": 8192
        },
        {
          "url": "http://127.0.0.1:57992/api/health?delay_ms=8&bytes=128",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 128,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.04,
            "tcp_connect": 0.59,
            "tls_handshake": 0.0,
            "ttfb": 9.54,
            "download": 0.14,
            "total": 10.31
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.04
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.04,
              "duration_ms": 0.59
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.63,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.63,
              "duration_ms": 9.54
            },
            {
              "phase": "download",
              "start_ms": 10.17,
              "duration_ms": 0.14
            }
          ],
          "ok": true,
          "label": "/api/health",
          "target_delay_ms": 8,
          "target_bytes": 128
        }
      ]
    },
    {
      "concurrency": 2,
      "count": 8,
      "wall_ms": 150.78,
      "sum_url_ms": 277.72,
      "speedup_factor": 1.84,
      "results": [
        {
          "url": "http://127.0.0.1:57992/api/auth?delay_ms=12&bytes=512",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 512,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.47,
            "tcp_connect": 1.02,
            "tls_handshake": 0.0,
            "ttfb": 14.09,
            "download": 0.14,
            "total": 15.72
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.47
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.47,
              "duration_ms": 1.02
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.49,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.49,
              "duration_ms": 14.09
            },
            {
              "phase": "download",
              "start_ms": 15.58,
              "duration_ms": 0.14
            }
          ],
          "ok": true,
          "label": "/api/auth",
          "target_delay_ms": 12,
          "target_bytes": 512
        },
        {
          "url": "http://127.0.0.1:57992/api/profile?delay_ms=28&bytes=1024",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 1024,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.06,
            "tcp_connect": 0.76,
            "tls_handshake": 0.0,
            "ttfb": 29.29,
            "download": 0.15,
            "total": 30.25
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.06
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.06,
              "duration_ms": 0.76
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.82,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.82,
              "duration_ms": 29.29
            },
            {
              "phase": "download",
              "start_ms": 30.11,
              "duration_ms": 0.15
            }
          ],
          "ok": true,
          "label": "/api/profile",
          "target_delay_ms": 28,
          "target_bytes": 1024
        },
        {
          "url": "http://127.0.0.1:57992/api/catalog?delay_ms=45&bytes=4096",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 4096,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.04,
            "tcp_connect": 0.55,
            "tls_handshake": 0.0,
            "ttfb": 46.41,
            "download": 0.18,
            "total": 47.19
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.04
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.04,
              "duration_ms": 0.55
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.59,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.59,
              "duration_ms": 46.41
            },
            {
              "phase": "download",
              "start_ms": 47.0,
              "duration_ms": 0.18
            }
          ],
          "ok": true,
          "label": "/api/catalog",
          "target_delay_ms": 45,
          "target_bytes": 4096
        },
        {
          "url": "http://127.0.0.1:57992/api/search?delay_ms=62&bytes=6144",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 6144,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.04,
            "tcp_connect": 0.5,
            "tls_handshake": 0.0,
            "ttfb": 63.48,
            "download": 0.34,
            "total": 64.36
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.04
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.04,
              "duration_ms": 0.5
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.54,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.54,
              "duration_ms": 63.48
            },
            {
              "phase": "download",
              "start_ms": 64.02,
              "duration_ms": 0.34
            }
          ],
          "ok": true,
          "label": "/api/search",
          "target_delay_ms": 62,
          "target_bytes": 6144
        },
        {
          "url": "http://127.0.0.1:57992/api/cart?delay_ms=18&bytes=768",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 768,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.58,
            "tls_handshake": 0.0,
            "ttfb": 19.41,
            "download": 0.17,
            "total": 20.22
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.58
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.63,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.63,
              "duration_ms": 19.41
            },
            {
              "phase": "download",
              "start_ms": 20.04,
              "duration_ms": 0.17
            }
          ],
          "ok": true,
          "label": "/api/cart",
          "target_delay_ms": 18,
          "target_bytes": 768
        },
        {
          "url": "http://127.0.0.1:57992/api/pricing?delay_ms=34&bytes=2048",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 2048,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.57,
            "tls_handshake": 0.0,
            "ttfb": 35.36,
            "download": 0.15,
            "total": 36.13
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.57
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.62,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.62,
              "duration_ms": 35.36
            },
            {
              "phase": "download",
              "start_ms": 35.98,
              "duration_ms": 0.15
            }
          ],
          "ok": true,
          "label": "/api/pricing",
          "target_delay_ms": 34,
          "target_bytes": 2048
        },
        {
          "url": "http://127.0.0.1:57992/api/recommendations?delay_ms=52&bytes=8192",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 8192,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.04,
            "tcp_connect": 0.5,
            "tls_handshake": 0.0,
            "ttfb": 53.31,
            "download": 0.16,
            "total": 54.01
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.04
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.04,
              "duration_ms": 0.5
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.54,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.54,
              "duration_ms": 53.31
            },
            {
              "phase": "download",
              "start_ms": 53.85,
              "duration_ms": 0.16
            }
          ],
          "ok": true,
          "label": "/api/recommendations",
          "target_delay_ms": 52,
          "target_bytes": 8192
        },
        {
          "url": "http://127.0.0.1:57992/api/health?delay_ms=8&bytes=128",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 128,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.07,
            "tcp_connect": 0.46,
            "tls_handshake": 0.0,
            "ttfb": 9.15,
            "download": 0.14,
            "total": 9.84
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.07
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.07,
              "duration_ms": 0.46
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.53,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.53,
              "duration_ms": 9.15
            },
            {
              "phase": "download",
              "start_ms": 9.68,
              "duration_ms": 0.14
            }
          ],
          "ok": true,
          "label": "/api/health",
          "target_delay_ms": 8,
          "target_bytes": 128
        }
      ]
    },
    {
      "concurrency": 4,
      "count": 8,
      "wall_ms": 90.83,
      "sum_url_ms": 281.6,
      "speedup_factor": 3.1,
      "results": [
        {
          "url": "http://127.0.0.1:57992/api/auth?delay_ms=12&bytes=512",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 512,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.25,
            "tcp_connect": 1.04,
            "tls_handshake": 0.0,
            "ttfb": 13.74,
            "download": 0.16,
            "total": 15.2
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.25
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.25,
              "duration_ms": 1.04
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.29,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.29,
              "duration_ms": 13.74
            },
            {
              "phase": "download",
              "start_ms": 15.03,
              "duration_ms": 0.16
            }
          ],
          "ok": true,
          "label": "/api/auth",
          "target_delay_ms": 12,
          "target_bytes": 512
        },
        {
          "url": "http://127.0.0.1:57992/api/profile?delay_ms=28&bytes=1024",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 1024,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.25,
            "tcp_connect": 2.02,
            "tls_handshake": 0.0,
            "ttfb": 29.16,
            "download": 0.16,
            "total": 31.61
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.25
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.25,
              "duration_ms": 2.02
            },
            {
              "phase": "tls_handshake",
              "start_ms": 2.27,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 2.27,
              "duration_ms": 29.16
            },
            {
              "phase": "download",
              "start_ms": 31.43,
              "duration_ms": 0.16
            }
          ],
          "ok": true,
          "label": "/api/profile",
          "target_delay_ms": 28,
          "target_bytes": 1024
        },
        {
          "url": "http://127.0.0.1:57992/api/catalog?delay_ms=45&bytes=4096",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 4096,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.06,
            "tcp_connect": 0.9,
            "tls_handshake": 0.0,
            "ttfb": 47.85,
            "download": 0.15,
            "total": 48.97
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.06
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.06,
              "duration_ms": 0.9
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.96,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.96,
              "duration_ms": 47.85
            },
            {
              "phase": "download",
              "start_ms": 48.81,
              "duration_ms": 0.15
            }
          ],
          "ok": true,
          "label": "/api/catalog",
          "target_delay_ms": 45,
          "target_bytes": 4096
        },
        {
          "url": "http://127.0.0.1:57992/api/search?delay_ms=62&bytes=6144",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 6144,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.24,
            "tcp_connect": 0.8,
            "tls_handshake": 0.0,
            "ttfb": 64.13,
            "download": 0.15,
            "total": 65.33
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.24
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.24,
              "duration_ms": 0.8
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.04,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.04,
              "duration_ms": 64.13
            },
            {
              "phase": "download",
              "start_ms": 65.17,
              "duration_ms": 0.15
            }
          ],
          "ok": true,
          "label": "/api/search",
          "target_delay_ms": 62,
          "target_bytes": 6144
        },
        {
          "url": "http://127.0.0.1:57992/api/cart?delay_ms=18&bytes=768",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 768,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.53,
            "tls_handshake": 0.0,
            "ttfb": 19.23,
            "download": 0.14,
            "total": 19.96
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.53
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.58,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.58,
              "duration_ms": 19.23
            },
            {
              "phase": "download",
              "start_ms": 19.81,
              "duration_ms": 0.14
            }
          ],
          "ok": true,
          "label": "/api/cart",
          "target_delay_ms": 18,
          "target_bytes": 768
        },
        {
          "url": "http://127.0.0.1:57992/api/pricing?delay_ms=34&bytes=2048",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 2048,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.53,
            "tls_handshake": 0.0,
            "ttfb": 35.48,
            "download": 0.22,
            "total": 36.29
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.53
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.58,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.58,
              "duration_ms": 35.48
            },
            {
              "phase": "download",
              "start_ms": 36.06,
              "duration_ms": 0.22
            }
          ],
          "ok": true,
          "label": "/api/pricing",
          "target_delay_ms": 34,
          "target_bytes": 2048
        },
        {
          "url": "http://127.0.0.1:57992/api/recommendations?delay_ms=52&bytes=8192",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 8192,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.03,
            "tcp_connect": 0.46,
            "tls_handshake": 0.0,
            "ttfb": 53.26,
            "download": 0.14,
            "total": 53.88
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.03
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.03,
              "duration_ms": 0.46
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.49,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.49,
              "duration_ms": 53.26
            },
            {
              "phase": "download",
              "start_ms": 53.75,
              "duration_ms": 0.14
            }
          ],
          "ok": true,
          "label": "/api/recommendations",
          "target_delay_ms": 52,
          "target_bytes": 8192
        },
        {
          "url": "http://127.0.0.1:57992/api/health?delay_ms=8&bytes=128",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 128,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.05,
            "tcp_connect": 0.56,
            "tls_handshake": 0.0,
            "ttfb": 9.63,
            "download": 0.11,
            "total": 10.36
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.05
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.05,
              "duration_ms": 0.56
            },
            {
              "phase": "tls_handshake",
              "start_ms": 0.61,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 0.61,
              "duration_ms": 9.63
            },
            {
              "phase": "download",
              "start_ms": 10.24,
              "duration_ms": 0.11
            }
          ],
          "ok": true,
          "label": "/api/health",
          "target_delay_ms": 8,
          "target_bytes": 128
        }
      ]
    },
    {
      "concurrency": 8,
      "count": 8,
      "wall_ms": 70.92,
      "sum_url_ms": 299.9,
      "speedup_factor": 4.23,
      "results": [
        {
          "url": "http://127.0.0.1:57992/api/auth?delay_ms=12&bytes=512",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 512,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.23,
            "tcp_connect": 1.52,
            "tls_handshake": 0.0,
            "ttfb": 14.68,
            "download": 0.34,
            "total": 16.77
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.23
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.23,
              "duration_ms": 1.52
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.75,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.75,
              "duration_ms": 14.68
            },
            {
              "phase": "download",
              "start_ms": 16.43,
              "duration_ms": 0.34
            }
          ],
          "ok": true,
          "label": "/api/auth",
          "target_delay_ms": 12,
          "target_bytes": 512
        },
        {
          "url": "http://127.0.0.1:57992/api/profile?delay_ms=28&bytes=1024",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 1024,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.06,
            "tcp_connect": 1.02,
            "tls_handshake": 0.0,
            "ttfb": 29.69,
            "download": 0.19,
            "total": 30.96
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.06
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.06,
              "duration_ms": 1.02
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.08,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.08,
              "duration_ms": 29.69
            },
            {
              "phase": "download",
              "start_ms": 30.77,
              "duration_ms": 0.19
            }
          ],
          "ok": true,
          "label": "/api/profile",
          "target_delay_ms": 28,
          "target_bytes": 1024
        },
        {
          "url": "http://127.0.0.1:57992/api/catalog?delay_ms=45&bytes=4096",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 4096,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.13,
            "tcp_connect": 1.96,
            "tls_handshake": 0.0,
            "ttfb": 48.69,
            "download": 0.27,
            "total": 51.06
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.13
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.13,
              "duration_ms": 1.96
            },
            {
              "phase": "tls_handshake",
              "start_ms": 2.09,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 2.09,
              "duration_ms": 48.69
            },
            {
              "phase": "download",
              "start_ms": 50.78,
              "duration_ms": 0.27
            }
          ],
          "ok": true,
          "label": "/api/catalog",
          "target_delay_ms": 45,
          "target_bytes": 4096
        },
        {
          "url": "http://127.0.0.1:57992/api/search?delay_ms=62&bytes=6144",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 6144,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.06,
            "tcp_connect": 3.1,
            "tls_handshake": 0.0,
            "ttfb": 64.26,
            "download": 0.15,
            "total": 67.56
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.06
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.06,
              "duration_ms": 3.1
            },
            {
              "phase": "tls_handshake",
              "start_ms": 3.16,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 3.16,
              "duration_ms": 64.26
            },
            {
              "phase": "download",
              "start_ms": 67.42,
              "duration_ms": 0.15
            }
          ],
          "ok": true,
          "label": "/api/search",
          "target_delay_ms": 62,
          "target_bytes": 6144
        },
        {
          "url": "http://127.0.0.1:57992/api/cart?delay_ms=18&bytes=768",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 768,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.06,
            "tcp_connect": 2.26,
            "tls_handshake": 0.0,
            "ttfb": 21.07,
            "download": 0.3,
            "total": 23.69
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.06
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.06,
              "duration_ms": 2.26
            },
            {
              "phase": "tls_handshake",
              "start_ms": 2.32,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 2.32,
              "duration_ms": 21.07
            },
            {
              "phase": "download",
              "start_ms": 23.39,
              "duration_ms": 0.3
            }
          ],
          "ok": true,
          "label": "/api/cart",
          "target_delay_ms": 18,
          "target_bytes": 768
        },
        {
          "url": "http://127.0.0.1:57992/api/pricing?delay_ms=34&bytes=2048",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 2048,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.04,
            "tcp_connect": 1.26,
            "tls_handshake": 0.0,
            "ttfb": 38.06,
            "download": 0.17,
            "total": 39.52
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.04
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.04,
              "duration_ms": 1.26
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.3,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.3,
              "duration_ms": 38.06
            },
            {
              "phase": "download",
              "start_ms": 39.36,
              "duration_ms": 0.17
            }
          ],
          "ok": true,
          "label": "/api/pricing",
          "target_delay_ms": 34,
          "target_bytes": 2048
        },
        {
          "url": "http://127.0.0.1:57992/api/recommendations?delay_ms=52&bytes=8192",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 8192,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.17,
            "tcp_connect": 1.68,
            "tls_handshake": 0.0,
            "ttfb": 55.18,
            "download": 0.25,
            "total": 57.28
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.17
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.17,
              "duration_ms": 1.68
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.85,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.85,
              "duration_ms": 55.18
            },
            {
              "phase": "download",
              "start_ms": 57.03,
              "duration_ms": 0.25
            }
          ],
          "ok": true,
          "label": "/api/recommendations",
          "target_delay_ms": 52,
          "target_bytes": 8192
        },
        {
          "url": "http://127.0.0.1:57992/api/health?delay_ms=8&bytes=128",
          "resolved_ip": "127.0.0.1",
          "tls_version": null,
          "status_line": "HTTP/1.0 200 OK",
          "status_code": 200,
          "body_bytes": 128,
          "content_type": "application/octet-stream",
          "server": "netprobe-loopback/2.0",
          "timings_ms": {
            "dns": 0.32,
            "tcp_connect": 1.12,
            "tls_handshake": 0.0,
            "ttfb": 11.34,
            "download": 0.27,
            "total": 13.06
          },
          "waterfall": [
            {
              "phase": "dns",
              "start_ms": 0.0,
              "duration_ms": 0.32
            },
            {
              "phase": "tcp_connect",
              "start_ms": 0.32,
              "duration_ms": 1.12
            },
            {
              "phase": "tls_handshake",
              "start_ms": 1.44,
              "duration_ms": 0.0
            },
            {
              "phase": "ttfb",
              "start_ms": 1.44,
              "duration_ms": 11.34
            },
            {
              "phase": "download",
              "start_ms": 12.78,
              "duration_ms": 0.27
            }
          ],
          "ok": true,
          "label": "/api/health",
          "target_delay_ms": 8,
          "target_bytes": 128
        }
      ]
    }
  ],
  "sample_dns_packet_hex": "4e5001000001000000000000036170690667697468756203636f6d0000010001",
  "sample_dns_domain": "api.github.com"
};
