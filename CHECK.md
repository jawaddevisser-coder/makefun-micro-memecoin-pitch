# CHECK — Verification notes

## Entry line

> UNPAIRED ($SOCK): the only coin backed by the world's lost socks - every token redeems for exactly one sock, and no sock has ever found its pair.

- Characters excluding trailing newline: 145 (gate: 1–160) — PASS
- UTF-8 text, one line, not only whitespace — PASS
- Original line, written fresh in this session; not copied from any other entry or the web.

## Local tests (grader-style), run 2026-12-08 ~09:15 WIB

Setup: entry copied to a temp folder (`/tmp/memecoin-test/copy`), chmod read-only (`a-w`), run from cwd=`/` as the current user, output dir `/tmp/memecoin-test/out` via `MAKEFUN_OUTPUT_DIR`.

| Test | Result |
| --- | --- |
| Run 1 (read-only copy, cwd=/, env output dir) | exit 0 |
| Run 2 (same, output to the same file) | exit 0 |
| Byte-identical between run 1 and run 2 (`cmp`) | YES |
| Normal run (no `MAKEFUN_OUTPUT_DIR`, cwd=/) | exit 0, output byte-identical to grader runs (script-dir fallback used) |

- `main.py` never writes to the repo folder first: it tries `MAKEFUN_OUTPUT_DIR`, then `/output/entry.txt`, then the script directory, each in its own `try/except OSError`.
- `/output` itself is never deleted, renamed, or chmodded by the program.

## Freshness

- `.makefun/freshness.json`: `wc -c` = 287 (with one trailing LF), round 34630809, drand-quicknet.
- Competition `opens_at`: 2026-12-08T00:00:00Z; the freshness round was issued after opening.

## Files

- `main.py` (stdlib only), `README.md` (3 live make.fun badges + bounty link), `LICENSE` (MIT, SPDX first line, copied from `~/workspace/makefun-micro/LICENSE-MIT.txt`), `STRATEGY.md`, `CHECK.md`, `.makefun/freshness.json`, `.makefun/owner.json`.
