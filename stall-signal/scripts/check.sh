#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TMP=${TMPDIR:-/tmp}/stall-signal-test-$$
trap 'rm -f "$TMP"' EXIT
cc -std=c11 -Wall -Wextra -Werror "$ROOT/firmware/test.c" "$ROOT/firmware/common/protocol.c" -o "$TMP"
"$TMP"
python3 -m py_compile "$ROOT/software/dashboard/main.py" "$ROOT/software/ml-pipeline/train_baseline.py"
printf '%s\n' 'Host C and Python syntax checks passed.'
printf '%s\n' 'Backend API tests require FastAPI, Pydantic v2, and pytest; run: python -m pytest software/dashboard/test_main.py'
