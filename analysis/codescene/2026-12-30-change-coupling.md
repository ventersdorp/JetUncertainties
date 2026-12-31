# File change coupling in JetUncertainties

CodeScene Cloud project 88825, configured branch `main`. The table transcribes the 13 visible pairs in the supplied Change Coupling screenshot on 30 December 2026. The common repository prefix is omitted. This is a filtered excerpt. The exact source revision and historical range are unverified.

The minimum degree was 29%, the overlay was None and the trend comparison was Month. All six displayed exclusions were selected (C/C++ Includes, Java Impls, C# Interfaces, Java Tests, Python Tests and C# Tests). Yellow links denote a stable trend. The monthly comparison does not establish the history used for the counts.

| File A | File B | Degree | Average revisions |
|---|---|---:|---:|
| Root/UncertaintyComponent.cxx | Root/ValidityHistogram.cxx | 76% | 7 |
| Root/Helpers.cxx | util/MakeCorrelationMatrixPlots.cxx | 76% | 7 |
| Root/CorrelationMatrix.cxx | Root/UncertaintyComponent.cxx | 76% | 7 |
| Root/CorrelationMatrix.cxx | util/MakeCorrelationMatrixPlots.cxx | 71% | 7 |
| Root/CombinedMassUncertaintyComponent.cxx | Root/CorrelationMatrix.cxx | 62% | 8 |
| Root/CorrelationMatrix.cxx | util/MakeUncertaintyPlots.cxx | 62% | 8 |
| Root/ConfigHelper.cxx | Root/UncertaintyEnum.cxx | 58% | 9 |
| Root/JetUncertaintiesTool.cxx | Root/UncertaintyEnum.cxx | 50% | 16 |
| JetUncertainties/FlavourUncertaintyComponent.h | JetUncertainties/JetUncertaintiesTool.h | 47% | 11 |
| JetUncertainties/JetUncertaintiesTool.h | JetUncertainties/UncertaintyEnum.h | 43% | 12 |
| Root/ConfigHelper.cxx | Root/JetUncertaintiesTool.cxx | 42% | 17 |
| Root/CorrelationMatrix.cxx | Root/JetUncertaintiesTool.cxx | 40% | 15 |
| Root/JetUncertaintiesTool.cxx | Root/PerJetFlavourUncertaintyComponent.cxx | 38% | 16 |

Five visible pairs include `Root/CorrelationMatrix.cxx`. Four include `Root/JetUncertaintiesTool.cxx`, with the highest visible degree for that file being 50% with `Root/UncertaintyEnum.cxx`. Average revisions describes the activity of the two files, not the number of shared changes. The view alone does not establish a direct code dependency, a cause or a design defect.

[CodeScene guide to Change Coupling](https://codescene.io/docs/guides/technical/change-coupling.html)

## Hover view for Root/JetUncertaintiesTool.cxx, 31 December 2026

The tooltip confirms the selected file. Nine highlighted lines are visible in the Month view. Four have matching rows in the visible table excerpt above. The other five lead to `Root/UncertaintyComponent.cxx`, `Root/ValidityHistogram.cxx`, `Root/CombinedMassUncertaintyComponent.cxx`, `util/MakeUncertaintyPlots.cxx` and `util/MakeCorrelationMatrixPlots.cxx`. Their degree and average revisions for this particular pairing are outside the captured table area.

The yellow links indicate stable trends. For example, the visible 76% for `UncertaintyComponent.cxx` and `ValidityHistogram.cxx` belongs to that pair alone. It cannot be assigned to either file's link with `JetUncertaintiesTool.cxx`. The two links to plotting utilities cross the Root and util directories. The graph does not explain why these files changed together.
