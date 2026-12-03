#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TMP=${TMPDIR:-/tmp}/entrydry-test-$$
trap 'rm -f "$TMP"' EXIT
cc -std=c11 -Wall -Wextra -Werror -I"$ROOT/firmware/common" "$ROOT/firmware/common/event.c" "$ROOT/firmware/test_event.c" -o "$TMP"
"$TMP"
python3 -m py_compile "$ROOT/software/dashboard/main.py" "$ROOT/software/ml-pipeline/train_baseline.py"
(cd "$ROOT/software/dashboard" && python3 -m pytest -q)
python3 "$ROOT/software/ml-pipeline/train_baseline.py"
