#!/bin/sh
set -eu
cd "$(dirname "$0")/../software/dashboard"
python -m pytest -q
