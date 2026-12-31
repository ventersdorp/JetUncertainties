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

The lower table capture confirms all nine highlighted relationships. Seven are within Root and two link to util.

The yellow links indicate stable trends. For example, the visible 76% for `UncertaintyComponent.cxx` and `ValidityHistogram.cxx` belongs to that pair alone. It cannot be assigned to either file's link with `JetUncertaintiesTool.cxx`. The two links to plotting utilities cross the Root and util directories. The graph does not explain why these files changed together.

## Separate MCP observations

For the same implementation file, the CodeScene MCP file inventory dated 30 December 2026 at 00:48:39 UTC returned different degrees for four previously checked pairs. In web / MCP order these were UncertaintyEnum.cxx (50% / 59%), ConfigHelper.cxx (42% / 48%), CorrelationMatrix.cxx (40% / 42%) and PerJetFlavourUncertaintyComponent.cxx (38% / 41%). The cause is unverified. All 18 rows above use the web view exclusively.

## By Commits at 50%, 31 December 2026

The screenshot confirms the first eight pairs in the table above, with unchanged degrees and average revisions. Month, no overlay and all six exclusions remained selected. The 50% pair is included.

| Displayed pairs | Minimum 29% | Minimum 50% |
|---|---:|---:|
| All | 18 | 8 |
| Involving `Root/JetUncertaintiesTool.cxx` | 9 | 1 |
| Involving `Root/CorrelationMatrix.cxx` | 5 | 4 |

The filter hid ten pairs. The only remaining partner of `JetUncertaintiesTool.cxx` is `UncertaintyEnum.cxx` (50%, 16 average revisions). Four pairs involving `CorrelationMatrix.cxx` remain at 76%, 71%, 62% and 62%. Their average revision counts range from seven to eight. The change in which file appears most connected reflects the display threshold. It provides no evidence of a change to the software or its history.

## Month and Year trends at 50%, 31 December 2026

Both screenshots show By Commits, a 50% minimum, no overlay and the same six exclusions. The eight file pairs, their displayed coupling percentages and average revision counts match across both views.

| Trend shown by the connecting lines | Month | Year |
|---|---:|---:|
| Stable (yellow) | 8 | 8 |
| Increasing (red) | 0 | 0 |
| Decreasing (blue) | 0 | 0 |

For example, the link between `Root/CorrelationMatrix.cxx` and `util/MakeCorrelationMatrixPlots.cxx` shows 71% coupling and seven average revisions. Its yellow line indicates a stable trend in both views. The screenshots do not establish that the historical percentage was exactly 71% at each earlier date. The ten pairs hidden by the 50% filter are outside this comparison.

## Across Commits at 34%, 31 December 2026

The screenshot shows Month, no overlay and the same six selected exclusion filters. The nine fully visible rows are transcribed below. The next row is cut off. The project’s rule for grouping separate commits is unverified.

| File A | File B | Degree | Average revisions |
|---|---|---:|---:|
| testingMacros/python_scripts/CorrelationMatrixHelpers.py | testingMacros/python_scripts/Make4DCorrelationMatrix.py | 100% | 5 |
| Root/ClosebyUncertaintyComponent.cxx | Root/PunchthroughUncertaintyComponent.cxx | 100% | 5 |
| JetUncertainties/UncertaintyComponent.h | JetUncertainties/UncertaintyHistogram.h | 85% | 7 |
| JetUncertainties/PileupUncertaintyComponent.h | JetUncertainties/UncertaintyHistogram.h | 83% | 6 |
| JetUncertainties/PileupUncertaintyComponent.h | JetUncertainties/UncertaintyComponent.h | 83% | 6 |
| JetUncertainties/CombinedMassUncertaintyComponent.h | JetUncertainties/UncertaintyGroup.h | 83% | 6 |
| Root/UncertaintyComponent.cxx | Root/ValidityHistogram.cxx | 77% | 9 |
| JetUncertainties/UncertaintyComponent.h | JetUncertainties/UncertaintySet.h | 76% | 7 |
| JetUncertainties/UncertaintyGroup.h | util/OptionHelper.h | 76% | 7 |

All nine degrees exceed 50%, already more than the eight pairs in By Commits at 50% with Month selected. A lower display threshold alone cannot account for this difference. The two 100% pairs each have only five average revisions, so neither establishes a design defect or predicts future changes. The pair Root/UncertaintyComponent.cxx and Root/ValidityHistogram.cxx appears at 76% with seven average revisions By Commits and 77% with nine Across Commits. This compares methods of grouping changes, not two dates.

## Across Commits at 50%, 31 December 2026

With Month selected, no overlay and the same six exclusions, the first nine rows match the 34% excerpt above. Three further rows are fully visible across the overlapping captures.

| File A | File B | Degree | Average revisions |
|---|---|---:|---:|
| JetUncertainties/UncertaintyHistogram.h | JetUncertainties/UncertaintySet.h | 76% | 7 |
| Root/Helpers.cxx | util/MakeCorrelationMatrixPlots.cxx | 75% | 8 |
| Root/CorrelationMatrix.cxx | util/MakeCorrelationMatrixPlots.cxx | 75% | 8 |

Of the first 12 pairs, nine are absent from the complete By Commits list at 50%. Three appear in both views. UncertaintyComponent.cxx and ValidityHistogram.cxx score 76% By Commits and 77% Across Commits. Helpers.cxx and MakeCorrelationMatrixPlots.cxx score 76% and 75% respectively. CorrelationMatrix.cxx and MakeCorrelationMatrixPlots.cxx score 71% By Commits (seven average revisions) and 75% Across Commits (eight average revisions). The direction of the difference varies by pair.

This excerpt ends at 75%. The total number of pairs, full overlap and net difference remain unverified.
