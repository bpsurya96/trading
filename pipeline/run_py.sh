#!/usr/bin/env bash
set -euo pipefail
cd /home/bpsurya96/projects/Option_trading
NV_LIBS=$(.venv/bin/python -c 'import glob; print(":".join(glob.glob(".venv/lib/python3.12/site-packages/nvidia/*/lib")))')
export LD_LIBRARY_PATH="${NV_LIBS}:${LD_LIBRARY_PATH:-}"
export PYTHONUNBUFFERED=1
exec .venv/bin/python "$@"
