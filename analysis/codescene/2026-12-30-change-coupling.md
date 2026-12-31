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

With Month selected, no overlay and the same six exclusions, the screenshots show at least 74 distinct pairs involving 31 observed files. The first 12 rows and 68 further row appearances include six repeats with matching values. Each unordered pair of repository-relative paths counts once.

All eight By Commits pairs at 50% appear Across Commits. At least 66 pairs appear only Across Commits at this threshold. No pair appears only By Commits. The net difference is at least 66 pairs. The comparison changes the grouping of edits, so the difference cannot be interpreted as growth over time.

The captures reach 50%. One boundary within the 66% rows lacks an overlapping pair. The first capture ends with CorrelationMatrix.cxx and ValidityHistogram.cxx and the next starts with FlavourUncertaintyComponent.h and PileupUncertaintyComponent.h. The total remains a lower bound.

### Interpretation

Root/UncertaintyComponent.cxx and Root/UncertaintyEnum.cxx each have 13 observed partners. Root/JetUncertaintiesTool.cxx has two. Its pairing with Root/UncertaintyEnum.cxx measures 50% By Commits and 59% Across Commits. Its pairing with Root/UncertaintyComponent.cxx measures 38% and 50% respectively. The latter crosses the display threshold even though the association was already visible at 29%.

The percentage can also fall. Root/CorrelationMatrix.cxx and Root/UncertaintyComponent.cxx measure 76% By Commits and 70% Across Commits. Historical co-change alone establishes neither a direct source dependency nor a reason to refactor.

### Observed pairs

The last column gives the By Commits degree for pairs meeting the same 50% threshold. A blank means the pair did not appear in that filtered view. Average revisions refer to Across Commits.

| File A | File B | Across Commits | Average revisions | By Commits ≥50% |
|---|---|---:|---:|---:|
| testingMacros/python_scripts/CorrelationMatrixHelpers.py | testingMacros/python_scripts/Make4DCorrelationMatrix.py | 100% | 5 |  |
| Root/ClosebyUncertaintyComponent.cxx | Root/PunchthroughUncertaintyComponent.cxx | 100% | 5 |  |
| JetUncertainties/UncertaintyComponent.h | JetUncertainties/UncertaintyHistogram.h | 85% | 7 |  |
| JetUncertainties/PileupUncertaintyComponent.h | JetUncertainties/UncertaintyHistogram.h | 83% | 6 |  |
| JetUncertainties/PileupUncertaintyComponent.h | JetUncertainties/UncertaintyComponent.h | 83% | 6 |  |
| JetUncertainties/CombinedMassUncertaintyComponent.h | JetUncertainties/UncertaintyGroup.h | 83% | 6 |  |
| Root/UncertaintyComponent.cxx | Root/ValidityHistogram.cxx | 77% | 9 | 76% |
| JetUncertainties/UncertaintyComponent.h | JetUncertainties/UncertaintySet.h | 76% | 7 |  |
| JetUncertainties/UncertaintyGroup.h | util/OptionHelper.h | 76% | 7 |  |
| JetUncertainties/UncertaintyHistogram.h | JetUncertainties/UncertaintySet.h | 76% | 7 |  |
| Root/Helpers.cxx | util/MakeCorrelationMatrixPlots.cxx | 75% | 8 | 76% |
| Root/CorrelationMatrix.cxx | util/MakeCorrelationMatrixPlots.cxx | 75% | 8 | 71% |
| testingMacros/python_scripts/CorrelationMatrixHelpers.py | util/MakeCorrelationMatrixPlots.cxx | 71% | 7 |  |
| Root/PileupUncertaintyComponent.cxx | Root/UncertaintySet.cxx | 71% | 7 |  |
| testingMacros/python_scripts/Make4DCorrelationMatrix.py | util/MakeCorrelationMatrixPlots.cxx | 71% | 7 |  |
| JetUncertainties/FlavourUncertaintyComponent.h | JetUncertainties/UncertaintyHistogram.h | 70% | 9 |  |
| Root/PileupUncertaintyComponent.cxx | Root/UncertaintyComponent.cxx | 70% | 9 |  |
| Root/Helpers.cxx | Root/UncertaintyComponent.cxx | 70% | 9 |  |
| Root/CorrelationMatrix.cxx | Root/UncertaintyComponent.cxx | 70% | 9 | 76% |
| Root/UncertaintyComponent.cxx | testingMacros/python_scripts/Make4DCorrelationMatrix.py | 66% | 8 |  |
| Root/UncertaintyComponent.cxx | testingMacros/python_scripts/CorrelationMatrixHelpers.py | 66% | 8 |  |
| Root/CorrelationMatrix.cxx | Root/ValidityHistogram.cxx | 66% | 8 |  |
| JetUncertainties/FlavourUncertaintyComponent.h | JetUncertainties/PileupUncertaintyComponent.h | 66% | 8 |  |
| Root/Helpers.cxx | Root/UncertaintyEnum.cxx | 66% | 9 |  |
| Root/UncertaintyComponent.cxx | Root/UncertaintyEnum.cxx | 66% | 11 |  |
| Root/UncertaintyComponent.cxx | util/MakeCorrelationMatrixPlots.cxx | 63% | 10 |  |
| Root/UncertaintyEnum.cxx | Root/ValidityHistogram.cxx | 63% | 10 |  |
| Root/CombinedMassUncertaintyComponent.cxx | Root/CorrelationMatrix.cxx | 63% | 10 | 62% |
| Root/ConfigHelper.cxx | Root/UncertaintyEnum.cxx | 63% | 11 | 58% |
| Root/UncertaintyEnum.cxx | testingMacros/python_scripts/Make4DCorrelationMatrix.py | 62% | 8 |  |
| Root/UncertaintyHistogram.cxx | Root/UncertaintySet.cxx | 62% | 8 |  |
| Root/UncertaintyEnum.cxx | testingMacros/python_scripts/CorrelationMatrixHelpers.py | 62% | 8 |  |
| Root/PileupUncertaintyComponent.cxx | Root/UncertaintyHistogram.cxx | 62% | 8 |  |
| Root/FlavourUncertaintyComponent.cxx | util/MakeCorrelationMatrixPlots.cxx | 60% | 10 |  |
| Root/UncertaintyEnum.cxx | util/MakeCorrelationMatrixPlots.cxx | 60% | 10 |  |
| Root/CorrelationMatrix.cxx | util/MakeUncertaintyPlots.cxx | 60% | 10 | 62% |
| Root/CombinedMassUncertaintyComponent.cxx | Root/ValidityHistogram.cxx | 60% | 10 |  |
| Root/UncertaintyComponent.cxx | util/MakeUncertaintyPlots.cxx | 60% | 12 |  |
| JetUncertainties/FlavourUncertaintyComponent.h | JetUncertainties/JetUncertaintiesTool.h | 59% | 14 |  |
| Root/JetUncertaintiesTool.cxx | Root/UncertaintyEnum.cxx | 59% | 19 | 50% |
| JetUncertainties/ConfigHelper.h | JetUncertainties/UncertaintyHistogram.h | 58% | 9 |  |
| JetUncertainties/FlavourUncertaintyComponent.h | JetUncertainties/UncertaintyComponent.h | 58% | 9 |  |
| Root/UncertaintyComponent.cxx | Root/UncertaintySet.cxx | 58% | 9 |  |
| JetUncertainties/UncertaintyEnum.h | testingMacros/python_scripts/Make4DCorrelationMatrix.py | 58% | 9 |  |
| JetUncertainties/UncertaintyEnum.h | testingMacros/python_scripts/CorrelationMatrixHelpers.py | 58% | 9 |  |
| Root/ValidityHistogram.cxx | util/MakeCorrelationMatrixPlots.cxx | 58% | 9 |  |
| Root/UncertaintyEnum.cxx | util/MakeUncertaintyPlots.cxx | 58% | 12 |  |
| Root/CombinedMassUncertaintyComponent.cxx | util/MakeCorrelationMatrixPlots.cxx | 57% | 11 |  |
| Root/ValidityHistogram.cxx | util/MakeUncertaintyPlots.cxx | 57% | 11 |  |
| Root/ClosebyUncertaintyComponent.cxx | util/MakeUncertaintyPlots.cxx | 55% | 9 |  |
| Root/CorrelationMatrix.cxx | Root/UncertaintyEnum.cxx | 55% | 9 |  |
| Root/PunchthroughUncertaintyComponent.cxx | util/MakeUncertaintyPlots.cxx | 55% | 9 |  |
| Root/UncertaintyHistogram.cxx | util/MakeCorrelationMatrixPlots.cxx | 55% | 9 |  |
| testingMacros/python_scripts/Make4DCorrelationMatrix.py | util/MakeUncertaintyPlots.cxx | 55% | 9 |  |
| Root/FlavourUncertaintyComponent.cxx | Root/PileupUncertaintyComponent.cxx | 55% | 9 |  |
| testingMacros/python_scripts/CorrelationMatrixHelpers.py | util/MakeUncertaintyPlots.cxx | 55% | 9 |  |
| Root/PileupUncertaintyComponent.cxx | Root/UncertaintyEnum.cxx | 55% | 9 |  |
| Root/UncertaintyEnum.cxx | Root/UncertaintySet.cxx | 55% | 9 |  |
| Root/FlavourUncertaintyComponent.cxx | Root/Helpers.cxx | 55% | 9 |  |
| Root/FlavourUncertaintyComponent.cxx | Root/UncertaintySet.cxx | 55% | 9 |  |
| JetUncertainties/JetUncertaintiesTool.h | JetUncertainties/UncertaintyEnum.h | 55% | 15 |  |
| util/MakeCorrelationMatrixPlots.cxx | util/MakeUncertaintyPlots.cxx | 54% | 11 |  |
| Root/CombinedMassUncertaintyComponent.cxx | Root/UncertaintyComponent.cxx | 54% | 11 |  |
| JetUncertainties/ConfigHelper.h | JetUncertainties/UncertaintyEnum.h | 54% | 11 |  |
| JetUncertainties/UncertaintyEnum.h | JetUncertainties/UncertaintyHistogram.h | 52% | 10 |  |
| JetUncertainties/UncertaintyEnum.h | util/OptionHelper.h | 52% | 10 |  |
| JetUncertainties/Helpers.h | JetUncertainties/UncertaintyEnum.h | 52% | 10 |  |
| Root/ConfigHelper.cxx | Root/PerJetFlavourUncertaintyComponent.cxx | 52% | 10 |  |
| Root/UncertaintyComponent.cxx | Root/UncertaintyHistogram.cxx | 52% | 10 |  |
| Root/UncertaintyEnum.cxx | Root/UncertaintyHistogram.cxx | 50% | 10 |  |
| Root/FlavourUncertaintyComponent.cxx | Root/UncertaintyHistogram.cxx | 50% | 10 |  |
| Root/Helpers.cxx | util/MakeUncertaintyPlots.cxx | 50% | 10 |  |
| Root/PileupUncertaintyComponent.cxx | util/MakeUncertaintyPlots.cxx | 50% | 10 |  |
| Root/JetUncertaintiesTool.cxx | Root/UncertaintyComponent.cxx | 50% | 18 |  |

## Sum of Couplings, 31 December 2026

The four screenshots cover 85 distinct file paths in descending order from 204 to 8. The three overlaps match at UncertaintyGroup.h, UncertaintySet.h and the 13 rows from ParseCrossCalInput.py through PerJetFlavourUncertaintyComponent.h. Each path appears once below. The captures do not establish whether further rows follow.

[CodeScene’s guide to coupling health](https://helpcenter.codescene.com/en/help/articles/1844075-how-to-assess-coupling-health-in-codescene) describes this measure as the cumulative frequency of changes alongside other files. A commit changing A, B and C contributes two co-changes for A, one with B and one with C. A later change to A and B adds another. A then has three co-changes with two distinct partners.

### Implications for review

`Root/JetUncertaintiesTool.cxx` leads with 204 co-changes. Only two partners appear for it in the captured Across Commits results at 50%. Those results count distinct pairs meeting a percentage threshold under a different grouping rule. The aggregate cannot be reconstructed from that filtered list.

The [hotspot and X-Ray results](2026-12-30-hotspots-xray.md) give the implementation a Code Health score of 1.82. Its high co-change count strengthens the case for reviewing `initialize` and `buildUncertaintyComponent` first. The header ranks second with 172 co-changes and scores 10 for Code Health. Review the interface when assessing the impact of implementation changes. The count alone gives no evidence that the header needs rewriting or that the two files always change together.

### Captured ranking

| Repository-relative path | Number of couplings |
|---|---:|
| `Root/JetUncertaintiesTool.cxx` | 204 |
| `JetUncertainties/JetUncertaintiesTool.h` | 172 |
| `Root/UncertaintyEnum.cxx` | 153 |
| `JetUncertainties/UncertaintyEnum.h` | 153 |
| `Root/CorrelationMatrix.cxx` | 152 |
| `Root/UncertaintyComponent.cxx` | 148 |
| `util/MakeUncertaintyPlots.cxx` | 141 |
| `util/MakeCorrelationMatrixPlots.cxx` | 138 |
| `Root/Helpers.cxx` | 127 |
| `Root/CombinedMassUncertaintyComponent.cxx` | 114 |
| `Root/ValidityHistogram.cxx` | 108 |
| `JetUncertainties/Helpers.h` | 105 |
| `testingMacros/python_scripts/PlotHelpers.py` | 103 |
| `testingMacros/python_scripts/Make4DCorrelationMatrix.py` | 103 |
| `testingMacros/python_scripts/CorrelationMatrixHelpers.py` | 103 |
| `JetUncertainties/FlavourUncertaintyComponent.h` | 98 |
| `util/testTool.cxx` | 83 |
| `JetUncertainties/UncertaintyHistogram.h` | 81 |
| `JetUncertainties/CorrelationMatrix.h` | 81 |
| `Root/PileupUncertaintyComponent.cxx` | 80 |
| `JetUncertainties/UncertaintyGroup.h` | 78 |
| `util/OptionHelper.h` | 76 |
| `Root/UncertaintyHistogram.cxx` | 75 |
| `Root/FlavourUncertaintyComponent.cxx` | 73 |
| `Root/PerJetFlavourUncertaintyComponent.cxx` | 70 |
| `Root/PunchthroughUncertaintyComponent.cxx` | 69 |
| `Root/ClosebyUncertaintyComponent.cxx` | 69 |
| `Root/UncertaintySet.cxx` | 65 |
| `Root/ConfigHelper.cxx` | 65 |
| `JetUncertainties/CombinedMassUncertaintyComponent.h` | 65 |
| `testingMacros/run/makeStrongReductionTests.py` | 61 |
| `testingMacros/InputScripts/Prerec2012/MakeFileForMJB.py` | 61 |
| `testingMacros/InputScripts/Moriond2016/ParsebJESInput.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/ParsePunchthroughInput.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/ParsePileupInput.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/ParseNonClosureInput.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/ParseInsituInput_MJB.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/ParseInsituInput.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/ParseInputs.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/ParseHighPtInput.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/MakeFileForMJB.py` | 61 |
| `testingMacros/InputScripts/ICHEP2016/CalculateHighPtTerm.py` | 61 |
| `JetUncertainties/UncertaintyComponent.h` | 59 |
| `Root/FFJetSmearingTool.cxx` | 57 |
| `JetUncertainties/ConfigHelper.h` | 54 |
| `JetUncertainties/PileupUncertaintyComponent.h` | 53 |
| `JetUncertainties/UncertaintySet.h` | 49 |
| `testingMacros/python_scripts/ConvertOldHistosToNewHistos.py` | 42 |
| `testingMacros/python_scripts/AtlasStyleMacro.py` | 42 |
| `testingMacros/code/MakeUncertaintyPlots.C` | 42 |
| `testingMacros/InputScripts/Prerec2012/ProviderHistoHelpers.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParsebJESInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParsePunchthroughInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParsePileupInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParseNonClosureInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParseInsituInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParseInputs.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParseHighPtInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParseFlavourInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParseEtaIntercalInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/ParseCrossCalInput.py` | 42 |
| `testingMacros/InputScripts/Prerec2012/Parse2012Input.py` | 42 |
| `Root/PtUncertaintyComponent.cxx` | 42 |
| `Root/PtMassEtaUncertaintyComponent.cxx` | 42 |
| `Root/PtEtaUncertaintyComponent.cxx` | 42 |
| `Root/PtAbsMassUncertaintyComponent.cxx` | 42 |
| `testingMacros/python_scripts/CombineRootFiles.py` | 31 |
| `Root/ResolutionHelper.cxx` | 28 |
| `Root/PtLogPtMassForTagSFUncertaintyComponent.cxx` | 24 |
| `Root/UncertaintyGroup.cxx` | 22 |
| `JetUncertainties/FFJetSmearingTool.h` | 20 |
| `Root/LargeRTopologyUncertaintyComponent.cxx` | 16 |
| `JetUncertainties/PerJetFlavourUncertaintyComponent.h` | 15 |
| `testingMacros/atlasstyle/AtlasStyle.C` | 11 |
| `JetUncertainties/ValidityHistogram.h` | 11 |
| `JetUncertainties/PunchthroughUncertaintyComponent.h` | 11 |
| `JetUncertainties/PtUncertaintyComponent.h` | 11 |
| `JetUncertainties/PtMassUncertaintyComponent.h` | 11 |
| `JetUncertainties/PtMassEtaUncertaintyComponent.h` | 11 |
| `JetUncertainties/PtEtaUncertaintyComponent.h` | 11 |
| `util/FFJetSmearingTool_MyExample.cxx` | 9 |
| `util/testResolution.cxx` | 8 |
| `util/testBJetRegression.cxx` | 8 |
| `Root/ConstantUncertaintyComponent.cxx` | 8 |
| `JetUncertainties/ConstantUncertaintyComponent.h` | 8 |
