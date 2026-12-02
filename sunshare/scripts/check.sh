#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
BIN="${TMPDIR:-/tmp}/sunshare-protocol-test"
cc -std=c11 -Wall -Wextra -Werror -I"$ROOT/firmware/common" "$ROOT/firmware/common/protocol.c" "$ROOT/firmware/common/test_protocol.c" -o "$BIN"
"$BIN"
python3 -m py_compile "$ROOT/software/dashboard/app.py" "$ROOT/software/ml-pipeline/train_baseline.py"
python3 "$ROOT/software/ml-pipeline/train_baseline.py"
