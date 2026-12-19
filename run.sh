#!/usr/bin/env sh
# Eddy's Encoder - standalone browser mode (Linux / macOS)
cd "$(dirname "$0")" || exit 1
exec python3 run-standalone.py "$@"
