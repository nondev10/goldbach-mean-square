#!/usr/bin/env bash
# Compile the whole development without lake and without elan.
#
# Lake normally resolves `import Goldbach.X` through `lake build`; here we do the
# same job by hand so the project depends on nothing but a Lean binary:
# every module is compiled to `build/lib/Goldbach/X.olean`, and `LEAN_PATH`
# points the compiler at that directory.
#
# Usage:  bash scripts/build.sh [/path/to/lean.exe]
set -euo pipefail

cd "$(dirname "$0")/.."
if [ -n "${1:-}" ]; then
  LEAN="$1"
elif [ -n "${LEAN:-}" ]; then
  LEAN="$LEAN"
else
  # auto-detect: the clean install, then PATH, then any decodable fallback
  LEAN=""
  for cand in /d/Lean/lean4/bin/lean.exe /d/lean/lean4/bin/lean.exe; do
    if [ -x "$cand" ]; then LEAN="$cand"; break; fi
  done
  if [ -z "$LEAN" ] && command -v lean >/dev/null 2>&1; then
    LEAN="$(command -v lean)"
  fi
  if [ -z "$LEAN" ]; then
    LEAN="$(find /d/Lean -maxdepth 4 -name lean.exe -type f 2>/dev/null | head -1)"
  fi
fi
OUT="build/lib"
mkdir -p "$OUT/Goldbach"
# Lean is a Windows binary: LEAN_PATH must be a native path, not an MSYS one.
if command -v cygpath >/dev/null 2>&1; then
  export LEAN_PATH="$(cygpath -w "$PWD/$OUT")"
else
  export LEAN_PATH="$PWD/$OUT"
fi

if [ -z "$LEAN" ] || { [ ! -f "$LEAN" ] && [ ! -x "$LEAN" ]; }; then
  echo "lean binary not found (looked for /d/Lean/lean4/bin/lean.exe and PATH)" >&2
  echo "pass the path as the first argument, or set LEAN" >&2
  exit 1
fi

echo "lean: $LEAN"
"$LEAN" --version

MODULES="Goldbach/Statement Goldbach/Basic Goldbach/Statements Goldbach/Symmetry Goldbach/Refine Goldbach/ThreePrimes Goldbach/Compute Goldbach/Partners Goldbach/Counting Goldbach/Verified"

for m in $MODULES; do
  echo "== compiling $m"
  "$LEAN" -o "$OUT/$m.olean" "$m.lean"
done

echo "== compiling root module"
"$LEAN" -o "$OUT/Goldbach.olean" Goldbach.lean

echo
echo "build OK — oleans in $OUT"
