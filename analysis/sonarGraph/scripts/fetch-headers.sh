#!/bin/bash
# Copies the header files JetUncertainties needs out of the ATLAS AnalysisBase
# 25.2.122 Docker image into ~/dev/jetunc-sonargraph/deps. Changes nothing else.
set -eu
BASE="${BASE:-$HOME/dev/jetunc-sonargraph}"
IMAGE="${IMAGE:-gitlab-registry.cern.ch/atlas/athena/analysisbase@sha256:3c530ae4694b73563e6466411290d0da1d0167d418fbceae95d5b3f7bb69e7ad}"
PLATFORM_DIR=InstallArea/x86_64-el9-gcc15-opt
REL=25.2.122
HERE="$(cd "$(dirname "$0")" && pwd)"

docker info >/dev/null 2>&1 || { echo "STOP: Docker is not running. Open Docker Desktop, wait for 'Engine running', try again."; exit 1; }
docker image inspect "$IMAGE" >/dev/null 2>&1 || {
  echo "STOP: the AnalysisBase image is not on this Mac. To download it (several GB), run:"
  echo "  docker pull --platform linux/amd64 $IMAGE"; exit 1; }

mkdir -p "$BASE/deps/packages" "$BASE/deps/externals"
PKGS="$(grep -v '^#' "$HERE/include-packages.txt" | tr '\n' ' ')"

# tar -h follows links, so the Mac receives real files, not links into the container
echo "1/2  ATLAS package headers ..."
docker run --rm --platform linux/amd64 --entrypoint /bin/tar "$IMAGE" \
  -C "/usr/AnalysisBase/$REL/$PLATFORM_DIR/src" -chf - $PKGS | tar -xf - -C "$BASE/deps/packages"
echo "2/2  ROOT, Boost and Eigen headers (the slow one) ..."
docker run --rm --platform linux/amd64 --entrypoint /bin/tar "$IMAGE" \
  -C "/usr/AnalysisBaseExternals/$REL/$PLATFORM_DIR" -chf - include | tar -xf - -C "$BASE/deps/externals"

ok=1
for f in packages/Event/xAOD/xAODJet/xAODJet/Jet.h packages/Control/AthToolSupport/AsgTools/AsgTools/AsgTool.h \
         externals/include/TFile.h externals/include/eigen3/Eigen/Core externals/include/boost/version.hpp; do
  if [ -f "$BASE/deps/$f" ]; then echo "  found   $f"; else echo "  MISSING $f"; ok=0; fi
done
[ $ok = 1 ] && echo "DONE: headers are in $BASE/deps" || { echo "INCOMPLETE: see MISSING lines above"; exit 1; }
