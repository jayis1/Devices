#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
OUT=${TMPDIR:-/tmp}/steadystep-test
cc -std=c11 -Wall -Wextra -Werror -I"$ROOT/firmware/common" "$ROOT/firmware/common/protocol.c" "$ROOT/firmware/common/test_protocol.c" -o "$OUT"
"$OUT"
