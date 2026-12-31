# File change coupling in JetUncertainties

CodeScene Cloud project 88825, configured branch `main`. The table transcribes 18 distinct pairs in the overlapping CodeScene Change Coupling screenshots from 30 and 31 December 2026. The common repository prefix is omitted. This covers the displayed table down to its final 29% row. The exact source revision and historical range are unverified.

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
| Root/JetUncertaintiesTool.cxx | Root/UncertaintyComponent.cxx | 38% | 16 |
| Root/JetUncertaintiesTool.cxx | util/MakeUncertaintyPlots.cxx | 35% | 17 |
| Root/JetUncertaintiesTool.cxx | Root/ValidityHistogram.cxx | 33% | 15 |
| Root/JetUncertaintiesTool.cxx | util/MakeCorrelationMatrixPlots.cxx | 31% | 16 |
| Root/CombinedMassUncertaintyComponent.cxx | Root/JetUncertaintiesTool.cxx | 29% | 17 |

Five visible pairs include `Root/CorrelationMatrix.cxx`. Nine include `Root/JetUncertaintiesTool.cxx`, with the highest visible degree for that file being 50% with `Root/UncertaintyEnum.cxx`. Average revisions describes the activity of the two files, not the number of shared changes. The view alone does not establish a direct code dependency, a cause or a design defect.

[CodeScene guide to Change Coupling](https://codescene.io/docs/guides/technical/change-coupling.html)

## Hover view for Root/JetUncertaintiesTool.cxx, 31 December 2026

The lower table capture confirms all nine highlighted relationships. Seven are within Root and two link to util. Based on the displayed percentages, a 50% minimum would leave eight pairs across the project and one involving this file. This is a prediction for the filtered view.

The yellow links indicate stable trends. For example, the visible 76% for `UncertaintyComponent.cxx` and `ValidityHistogram.cxx` belongs to that pair alone. It cannot be assigned to either file's link with `JetUncertaintiesTool.cxx`. The two links to plotting utilities cross the Root and util directories. The graph does not explain why these files changed together.

## Separate MCP observations

For the same implementation file, the CodeScene MCP file inventory dated 30 December 2026 at 00:48:39 UTC returned different degrees for four previously checked pairs. In web / MCP order these were UncertaintyEnum.cxx (50% / 59%), ConfigHelper.cxx (42% / 48%), CorrelationMatrix.cxx (40% / 42%) and PerJetFlavourUncertaintyComponent.cxx (38% / 41%). The cause is unverified. All 18 rows above use the web view exclusively.
