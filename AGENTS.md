# AGENTS.md

Notes for agents working in this repository.

## What this repo is

A make.fun bounty entry: `main.py` writes a short Bitcoin outlook ending in
one Christmas Day 2026 price call to `/output/entry.txt`. The competition
gate requires UTF-8 text of 1–800 characters, not only whitespace.

## Rules

- The entry text in `main.py` is fixed and date-checked. Do not change any
  figure without verifying it against a public source dated within a few
  days of the change, and record the source and date in `BUILD_LOG.md`.
- Never invent figures. If a figure cannot be verified, leave it out or
  phrase it qualitatively.
- Keep the entry within 1–800 characters. After any edit, run
  `python3 main.py /tmp/entry.txt` and check the character count before
  committing.
- Do not add network calls to `main.py`: the graded run has no network and
  must be deterministic.
- Do not fabricate transcripts, logs, or build records. `BUILD_LOG.md`
  describes only work actually done.

## Checks

```sh
python3 main.py /tmp/entry.txt   # local run, no /output needed
python3 -c "print(len(open('/tmp/entry.txt', encoding='utf-8').read()))"
```

CI (`.github/workflows/verify.yml`) runs `main.py` and enforces the gate.
