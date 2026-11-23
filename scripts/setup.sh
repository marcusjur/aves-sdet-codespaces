#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m venv .venv
.venv/bin/python -m pip install --disable-pip-version-check -r requirements.txt
chmod +x bin/bwa bin/bwa-linux-x86_64
.venv/bin/python scripts/smoke_check.py
