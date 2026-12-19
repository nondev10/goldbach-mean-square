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
LEAN="${1:-${LEAN:-D:/Lean/v2-toolchain/lean-4.37.1-windows/bin/lean.exe}}"
OUT="build/lib"
mkdir -p "$OUT/Goldbach"
export LEAN_PATH="$PWD/$OUT"

if [ ! -x "$LEAN" ] && [ ! -f "$LEAN" ]; then
  echo "lean binary not found at: $LEAN" >&2
  echo "pass the path as the first argument, or set LEAN" >&2
  exit 1
fi

echo "lean: $LEAN"
"$LEAN" --version

MODULES="Goldbach/Statement Goldbach/Basic Goldbach/Statements Goldbach/Symmetry Goldbach/Refine Goldbach/ThreePrimes Goldbach/Compute Goldbach/Partners Goldbach/Verified"

for m in $MODULES; do
  echo "== compiling $m"
  "$LEAN" -o "$OUT/$m.olean" "$m.lean"
done

echo "== compiling root module"
"$LEAN" -o "$OUT/Goldbach.olean" Goldbach.lean

echo
echo "build OK — oleans in $OUT"
