#!/usr/bin/env bash
# StageForge -- start the local server on 127.0.0.1:7444
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
  python3 -m venv .venv
  ./.venv/bin/pip install -q --upgrade pip
  ./.venv/bin/pip install -q -r requirements.txt
fi

export STAGEFORGE_PORT="${STAGEFORGE_PORT:-7444}"
exec ./.venv/bin/python server/app.py
