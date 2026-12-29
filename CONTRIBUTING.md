# Contributing to netprobe-http

Thank you for your interest in contributing! This project is **open to collaborators and contributors** — whether you want to fix a bug, add a benchmark or algorithm, sharpen documentation, or improve the interactive lab UI.

## How to Join

1. Browse open issues or pick an idea from the list below.
2. Comment on an issue (or open a new one with the **Feature or Research Idea** template) so we can coordinate and avoid duplicate work.
3. Fork the repository, create a focused branch (`feat/short-name` or `fix/short-name`), and open a Pull Request.

## Local Setup

```bash
python3 -m pip install -e .  # zero runtime dependencies (Python 3.11+ stdlib)
```

## Verify Before Opening a PR

```bash
python3 -m unittest discover -s tests -v
python3 scripts/run_local_bench.py
python3 scripts/generate_charts.py --input data/results/http_waterfall.json --out-dir /tmp/charts
```

## Open Ideas & Good First Issues

- Add TCP fallback when a UDP DNS response sets the truncation flag (`TC=1`, RFC 1035 Section 4.2.2).
- Add `AAAA` + `MX` + `TXT` synthetic loopback round-trip unit tests inside `tests/test_netprobe.py`.
- Add HTTP/1.1 `Transfer-Encoding: chunked` decoding and redirect-chain tracing (`--follow`).
- Add JSON-to-CSV export mode for `netprobe batch` so waterfall timings can be analyzed in spreadsheets.
- Add a live DNS response decoder tab inside `docs/index.html` where users can paste hex bytes and see parsed headers/records.

## PR Guidelines

- Keep changes focused and small; one feature or fix per PR.
- Include deterministic tests and verify CI passes.
- Never fabricate metrics or benchmark results — include the exact command and environment used for any reported numbers.
- Do not commit secrets, API keys, `.env` files, or build artifacts.
- By contributing, you agree that your contributions will be licensed under the repository's MIT License.
