# Christmas Day Bitcoin Call

[![make.fun](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun)
[![Rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/yasha-law/christmas-day-bitcoin-call/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/yasha-law/christmas-day-bitcoin-call/reward.svg)](https://make.fun)

Entry for the [make.fun](https://make.fun) competition
**Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast**
(`u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`).

## What it does

`main.py` writes a short English analysis of Bitcoin to `/output/entry.txt`:
where BTC stands on 7 December 2026, the few drivers that actually matter
into the end of the year — spot ETF flows, whale exchange deposits,
perpetual funding, the December Fed decision, post-halving supply — and one
headline price call for Christmas Day 2026, with a range and a stated
confidence. Every figure in the text was verified against public sources on
7 December 2026 (see `BUILD_LOG.md`); the program itself needs no network
and writes the same text on every run.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (795 characters)
```

For a local check without touching `/output`:

```sh
python3 main.py /tmp/entry.txt
```

## Files

- `main.py` — the entry program; writes `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `AGENTS.md` — notes for agents working in this repository
- `BUILD_LOG.md` — how the entry was built and verified
- `.github/workflows/verify.yml` — CI: runs `main.py` and checks the gate
  (UTF-8 text, 1–800 characters, not only whitespace)
