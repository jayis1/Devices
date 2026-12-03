#!/bin/sh
set -eu
# Local prototype only. This service is unauthenticated and must not be exposed publicly.
cd "$(dirname "$0")/../software/dashboard"
exec python -m uvicorn app:app --host 127.0.0.1 --port 8000
