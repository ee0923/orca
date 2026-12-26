#!/usr/bin/env bash
set +x
set -euo pipefail
: "${CUSTOMIZE_SCRIPT:?Missing CUSTOMIZE_SCRIPT bootstrap}"
umask 077
bootstrap=$(mktemp)
trap 'rm -f "$bootstrap"' EXIT
printf '%s\n' "$CUSTOMIZE_SCRIPT" > "$bootstrap"
unset CUSTOMIZE_SCRIPT
(
  cd source
  export SOURCE=.
  "$BASH" "$bootstrap"
)
python3 verify.py
