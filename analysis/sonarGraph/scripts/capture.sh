#!/bin/bash
# Runs every JetUncertainties library source file through ccspy, so Sonargraph
# knows each file's include folders (-I) and macros (-D).
# It only checks the code (-fsyntax-only): no program is built, no source is changed.
set -u
BASE="${BASE:-$HOME/dev/jetunc-sonargraph}"
SRC="${SRC:-$HOME/dev/JetUncertainties}"
CCSPY="${CCSPY:-$BASE/bin/ccspy}"
CXX="${CXX:-/usr/bin/clang++}"
OUT="$BASE/ccspy"; LOG="$BASE/capture.log"
HERE="$(cd "$(dirname "$0")" && pwd)"
unset CCSPY_CC CCSPY_CXX CCSPY_TARGET_DIR   # these would switch ccspy out of prefix mode

[ -x "$CCSPY" ] || { echo "STOP: no runnable ccspy at $CCSPY (Setup A, step 4)"; exit 1; }
[ -d "$SRC/Root" ] || { echo "STOP: source code not found at $SRC"; exit 1; }
[ -d "$BASE/deps/externals/include" ] || { echo "STOP: no headers in $BASE/deps (Setup A, step 6)"; exit 1; }

FLAGS=( -std=c++23 -fsyntax-only -w
  -DXAOD_STANDALONE -DXAOD_ANALYSIS -DROOTCORE -DROOT_CORE_THREAD_TBB
  '-DATLAS_PACKAGE_NAME="JetUncertainties"'
  '-DEIGEN_MATRIXBASE_PLUGIN="EventPrimitives/AmgMatrixBasePlugin.h"'
  '-DEIGEN_TRANSFORM_PLUGIN="EventPrimitives/AmgTransformPlugin.h"'
  "-I$SRC" )
while read -r p; do
  case "$p" in ''|'#'*) ;; *) FLAGS+=( "-I$BASE/deps/packages/$p" );; esac
done < "$HERE/include-packages.txt"
FLAGS+=( "-I$BASE/deps/externals/include" "-I$BASE/deps/externals/include/eigen3" )

mkdir -p "$OUT"; rm -f "$OUT"/*.txt; : > "$LOG"
total=0; clean=0
cd "$SRC" || exit 1
for f in Root/*.cxx src/components/*.cxx; do
  total=$((total+1))
  echo "=== $f" >> "$LOG"
  if "$CCSPY" "-ccspyTargetDir=$OUT" "$CXX" "${FLAGS[@]}" -c "$f" >> "$LOG" 2>&1
  then clean=$((clean+1)); echo "ok      $f"
  else echo "ERRORS  $f"; fi
done
n=$(ls "$OUT" | grep -c '\.txt$')
echo "----"
echo "Source files:   $total"
echo "Captured:       $n   (must equal the line above)"
echo "Compiled clean: $clean   (details of any errors: $LOG)"
[ "$n" = "$total" ]
