"""Generate zero-dependency dark Teal/Steel-Blue SVG charts and docs/data.js for netprobe-http v2.0."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any, Dict, List

BG = "#071117"
CARD = "#0d1d26"
GRID = "#1c3847"
TEXT = "#ecfeff"
MUTED = "#8ab4c4"

PHASE_COLORS = {
    "dns": "#38bdf8",
    "tcp_connect": "#2dd4bf",
    "tls_handshake": "#a78bfa",
    "ttfb": "#14b8a6",
    "download": "#f59e0b",
}


def _svg_header(w: int, h: int, title: str, subtitle: str) -> List[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'style="background:{BG};font-family:Inter,system-ui,-apple-system,sans-serif;border-radius:14px">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="{BG}" stroke="{GRID}" stroke-width="1"/>',
        f'<text x="28" y="34" fill="{TEXT}" font-size="16" font-weight="700">{html.escape(title)}</text>',
        f'<text x="28" y="54" fill="{MUTED}" font-size="12">{html.escape(subtitle)}</text>',
    ]


def chart_waterfall(data: Dict[str, Any], out_path: Path) -> None:
    w, h = 860, 380
    run = data["runs"][0]  # concurrency=1 baseline per-endpoint breakdown
    results = run["results"]
    max_ms = max(float(r["timings_ms"]["total"]) for r in results) * 1.12 or 1.0

    parts = _svg_header(
        w,
        h,
        "HTTP/1.1 Loopback Phase Timing Waterfall",
        "Real 127.0.0.1 TCP socket measurements across 8 simulated endpoint latencies",
    )
    parts.append(f'<rect x="28" y="72" width="{w - 56}" height="284" rx="10" fill="{CARD}" stroke="{GRID}"/>')
    gx, gw, y0 = 186, 560, 114
    for i in range(5):
        frac = i / 4.0
        xx = gx + frac * gw
        parts.append(f'<line x1="{xx:.1f}" y1="100" x2="{xx:.1f}" y2="336" stroke="{GRID}" stroke-dasharray="3,4"/>')
        parts.append(f'<text x="{xx:.1f}" y="348" text-anchor="middle" fill="{MUTED}" font-size="10.5">{frac * max_ms:.0f} ms</text>')

    for idx, r in enumerate(results):
        y = y0 + idx * 27
        parts.append(f'<text x="{gx - 12}" y="{y + 14}" text-anchor="end" fill="{TEXT}" font-size="11.5" font-weight="600">{html.escape(r["label"])}</text>')
        for span in r.get("waterfall", []):
            if span["duration_ms"] <= 0:
                continue
            x = gx + (span["start_ms"] / max_ms) * gw
            bw = max(2.0, (span["duration_ms"] / max_ms) * gw)
            col = PHASE_COLORS.get(span["phase"], "#14b8a6")
            parts.append(f'<rect x="{x:.1f}" y="{y + 1}" width="{bw:.1f}" height="17" rx="3" fill="{col}"/>')
        tot = float(r["timings_ms"]["total"])
        parts.append(f'<text x="{gx + (tot / max_ms) * gw + 8:.1f}" y="{y + 14}" fill="{MUTED}" font-size="11">{tot:.1f} ms</text>')

    # Legend
    lx = 186
    for phase in ("dns", "tcp_connect", "ttfb", "download"):
        parts.append(f'<rect x="{lx}" y="82" width="10" height="10" rx="2" fill="{PHASE_COLORS[phase]}"/>')
        parts.append(f'<text x="{lx + 15}" y="91" fill="{MUTED}" font-size="11">{phase}</text>')
        lx += 96
    parts.append("</svg>")
    out_path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def chart_concurrency(data: Dict[str, Any], out_path: Path) -> None:
    w, h = 860, 320
    runs = data["runs"]
    max_wall = max(float(r["wall_ms"]) for r in runs) * 1.15 or 1.0
    parts = _svg_header(
        w,
        h,
        "Concurrent Batch Probing: Wall Time & Speedup",
        "8 loopback endpoints probed with netprobe batch at concurrency 1, 2, 4, and 8",
    )
    parts.append(f'<rect x="28" y="72" width="{w - 56}" height="222" rx="10" fill="{CARD}" stroke="{GRID}"/>')
    gx, gw, gy, gh = 80, 700, 108, 134
    slot = gw / len(runs)
    for i, r in enumerate(runs):
        cx = gx + i * slot + slot * 0.5
        wall = float(r["wall_ms"])
        bh = max(4.0, (wall / max_wall) * gh)
        parts.append(f'<rect x="{cx - 42:.1f}" y="{gy + gh - bh:.1f}" width="84" height="{bh:.1f}" rx="8" fill="#14b8a6"/>')
        parts.append(f'<text x="{cx:.1f}" y="{gy + gh - bh - 10:.1f}" text-anchor="middle" fill="{TEXT}" font-size="12" font-weight="700">{wall:.1f} ms</text>')
        parts.append(f'<text x="{cx:.1f}" y="{gy + gh + 20}" text-anchor="middle" fill="{TEXT}" font-size="12" font-weight="600">c = {r["concurrency"]}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{gy + gh + 36}" text-anchor="middle" fill="#38bdf8" font-size="11.5" font-weight="700">{r["speedup_factor"]:.2f}x speedup</text>')
    parts.append("</svg>")
    out_path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def chart_dns_layout(data: Dict[str, Any], out_path: Path) -> None:
    w, h = 860, 260
    parts = _svg_header(
        w,
        h,
        "RFC 1035 DNS Query Wire-Format Layout (api.github.com, Type A)",
        f"Exact byte framing produced by dns_wire.build_query() — {len(bytes.fromhex(data['sample_dns_packet_hex']))} bytes total",
    )
    parts.append(f'<rect x="28" y="72" width="{w - 56}" height="164" rx="10" fill="{CARD}" stroke="{GRID}"/>')
    segs = [
        ("TXID (2B)", "4e 50", 92, "#38bdf8"),
        ("Flags (2B)", "01 00 (RD=1)", 108, "#0ea5e9"),
        ("Counts (8B)", "00 01 00 00 ...", 142, "#0284c7"),
        ("QNAME (16B)", "03 api 06 github 03 com 00", 252, "#14b8a6"),
        ("QTYPE (2B)", "00 01 (A)", 88, "#f59e0b"),
        ("QCLASS (2B)", "00 01 (IN)", 90, "#eab308"),
    ]
    x = 44
    for title, val, sw, col in segs:
        parts.append(f'<rect x="{x}" y="102" width="{sw - 6}" height="68" rx="8" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x + (sw - 6)/2:.1f}" y="128" text-anchor="middle" fill="{TEXT}" font-size="11.5" font-weight="700">{html.escape(title)}</text>')
        parts.append(f'<text x="{x + (sw - 6)/2:.1f}" y="150" text-anchor="middle" fill="{MUTED}" font-size="10.5">{html.escape(val)}</text>')
        x += sw
    parts.append(f'<text x="44" y="202" fill="{MUTED}" font-size="11">Raw hex: </text>')
    parts.append(f'<text x="98" y="202" fill="#5eead4" font-family="ui-monospace,monospace" font-size="11">{html.escape(data["sample_dns_packet_hex"])}</text>')
    parts.append("</svg>")
    out_path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/results/http_waterfall.json")
    parser.add_argument("--out-dir", default="docs/charts")
    parser.add_argument("--data-js", default="docs/data.js")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    chart_waterfall(data, out_dir / "http_waterfall.svg")
    chart_concurrency(data, out_dir / "concurrency_speedup.svg")
    chart_dns_layout(data, out_dir / "dns_packet_layout.svg")

    if args.data_js:
        js_path = Path(args.data_js)
        js_path.parent.mkdir(parents=True, exist_ok=True)
        js_path.write_text("window.NETPROBE_DATA = " + json.dumps(data, indent=2) + ";\n", encoding="utf-8")
    print(f"Generated 3 SVGs in {out_dir} and {args.data_js}")


if __name__ == "__main__":
    main()
