#!/usr/bin/env bash
# Run from the root of the Lean repository. The audit sources can stay outside it.
set -euo pipefail
reader=$(cd "$(dirname "$0")" && pwd)
if [[ ! -f Erdos117Exact.lean || ! -f lakefile.toml ]]; then
  echo "Start in the extracted project folder." >&2
  exit 2
fi
work=$(mktemp -d)
trap 'rm -f "$work"/Target117.{olean,olean.private,olean.server,ir,ir.sig,ilean}; rmdir "$work" || true' EXIT
lake build +Erdos117Exact
lake env bash -eu -c '
  reader=$1
  work=$2
  LEAN_PATH="$work:$LEAN_PATH"
  export LEAN_PATH
  lean -DautoImplicit=false -DrelaxedAutoImplicit=false -R "$reader" -o "$work/Target117.olean" "$reader/Target117.lean"
  lean -DautoImplicit=false -DrelaxedAutoImplicit=false -R "$reader" "$reader/Audit117.lean"
' review "$reader" "$work"
