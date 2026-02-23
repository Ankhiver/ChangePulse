# ChangePulse

A simple CLI tool that monitors a single URL and detects content changes.  
It stores the last known state in `state.json` and can print a short diff when a change is detected.

## Requirements
- Python 3.11+ (works with 3.13)

## Setup
1. Copy config: `config.example.json` -> `config.json`
2. Edit `config.json` and set your URL.
3. Run:
```bash
python main.py
```

## What to expect
- First run: `INIT: baseline saved`
- Next run (no change): `NO CHANGE`
- If content changed: `CHANGE DETECTED` + a short diff