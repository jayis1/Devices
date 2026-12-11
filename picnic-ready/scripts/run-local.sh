#!/bin/sh
set -eu
# Local prototype only: bind to loopback; never expose this unauthenticated API.
cd "$(dirname "$0")/.."
python -m uvicorn software.dashboard.app:app --host 127.0.0.1 --port 8000
