# JetUncertainties: analysis and Sonargraph course

Baseline: commit `bf6ab05` on `main`. Tool versions: Sonargraph Architect 27.8.1, macOS 26 on Apple silicon.

| Read in this order | What it is | Time |
|---|---|---|
| [1. Codebase analysis](01-codebase-analysis.md) | Purpose, languages, size, dependencies, build, structure | 15 min read |
| [2. Setup with ccspy](02-setup-ccspy.md) | Two setup sessions that prepare the Mac | 2 × 45 min |
| [3. Sonargraph tutorials](03-sonargraph-tutorials.md) | Eight sessions, each 30 min practice + 15 min review | 8 × 45 min |

Supporting files:

- `sonargraph/fetch-headers.sh`: copies the ATLAS, ROOT, Boost and Eigen headers out of Docker
- `sonargraph/capture.sh`: runs every library source file through ccspy
- `sonargraph/include-packages.txt`: the 45 ATLAS packages the code needs
- `sonargraph/jetunc-layers.arc`: architecture rules used in Session 6
- `data/function-complexity.csv`, `data/file-dependencies.csv`: measured data behind the analysis

## What has and has not been tested

- **Measured:** all counts in the codebase analysis.
- **Tested on Linux:** `capture.sh` records all 31 files with ccspy built from its GitHub source. `fetch-headers.sh` was tested against a stand-in for Docker, not the real ATLAS image.
- **Not tested:** the scripts on a Mac, and every click inside Sonargraph. Menu names come from the manual shipped inside Sonargraph 27.8.1. Expected Sonargraph results are predictions from the source code, and are marked as such.
