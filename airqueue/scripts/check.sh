#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
OBJ=$(mktemp "${TMPDIR:-/tmp}/airqueue-protocol.XXXXXX.o")
BIN=${OBJ%.o}
PYCACHE=$(mktemp -d "${TMPDIR:-/tmp}/airqueue-pycache.XXXXXX")
trap 'rm -f "$OBJ" "$BIN"; rm -rf "$PYCACHE"' EXIT
cc -std=c11 -Wall -Wextra -Werror -c "$ROOT/firmware/common/protocol.c" -o "$OBJ"
cc -std=c11 -Wall -Wextra -Werror "$ROOT/firmware/common/protocol.c" "$ROOT/firmware/common/test_protocol.c" -o "$BIN"
"$BIN"
PYTHONPYCACHEPREFIX="$PYCACHE" python3 -m py_compile "$ROOT/software/dashboard/app.py" "$ROOT/software/ml-pipeline/baseline.py"
python3 "$ROOT/software/ml-pipeline/baseline.py"
printf '%s\n' 'AirQueue portable checks passed (C compile, Python syntax, baseline smoke).'
