# Code Health review of Root/JetUncertaintiesTool.cxx

CodeScene project 88825, configured branch `main`, 30 December 2026. This review uses the [header-inclusive analysis](2026-12-30-header-scope.md), the Code Health map, Folder Summary and Virtual Code Review. The exact source commit was unavailable.

## Change over the preceding month

The file remained unhealthy at all three reported points. Its Code Health was 1.86 in December 2025, 1.86 in November 2026 and 1.82 in December 2026, rounded to two decimal places.

CodeScene identified three functions under Code Health Degradations. The reported C++ cyclomatic complexity threshold is 9.

| Function | Previous | Current | Change |
|---|---:|---:|---:|
| `initialize` | 101 | 103 | +2 |
| `buildUncertaintyComponent` | 76 | 77 | +1 |
| `addBJetRegressionComponents` | Unknown | 12 | Unknown |

The first two functions already exceeded the threshold. The third exceeds it by 3, but the review gives no previous value. The review does not attribute a specific share of the 0.04 decline to each function.

## Where the complexity is concentrated

The system map scored the project at 6.98 and the Root folder at 5.73. The folder contains 30 files and 8,159 measured lines. JetUncertaintiesTool.cxx accounts for 2,327 of those lines (28.5%) and was changed in seven commits over one year. The system map displayed 192 files while the file inventory returned 179. The reason for the difference remains unverified.

The review lists three critical and nine advisory categories. Fourteen of 95 functions had multiple regions of nested logic (73 bumps in total). All five functions flagged for deep nesting also appeared in the Bumpy Road list.

| Function | Bumps | Maximum nesting depth |
|---|---:|---:|
| `initialize` | 22 | 4 |
| `buildUncertaintyComponent` | 13 | 5 |
| `addUncertaintyComponent` | 6 | 4 |
| `updateTagScaleFactor` | 4 | 5 |
| `updateTagEfficiency` | 3 | 4 |

The first two functions account for 35 of 73 bumps and both increased in cyclomatic complexity. They warrant closer inspection for maintainability. These measures do not evaluate scientific correctness.

## Modularity Issue

The Virtual Code Review for `Root/JetUncertaintiesTool.cxx` reports 95 functions and flags a risk of the module evolving into a Brain Class. This advisory concerns the organisation of the class as a whole. The count alone cannot establish how many distinct responsibilities the class has.

CodeScene recommends looking for groups of functions that perform separate tasks or operate on different data. If such a group has a clear purpose, Extract Class would move the related functions and data into a separate class while preserving behaviour. The [X-Ray results](2026-12-30-hotspots-xray.md) provided no specific structural recommendation. Neither view identifies a verified group to extract.

## Complex Method

The expanded CodeScene Virtual Code Review on 30 December 2026 flags 14 of 95 functions (14.7%). The C++ recommendation displayed is cyclomatic complexity (CC) below 9. The table transcribes the review with the common `JetUncertaintiesTool::` prefix omitted.

| Method | CC |
|---|---:|
| `initialize` | 103 |
| `buildUncertaintyComponent` | 77 |
| `applyCorrection` | 52 |
| `addUncertaintyComponent` | 20 |
| `updateTau32WTA` | 15 |
| `updateTau21WTA` | 15 |
| `readHistoFromParam` | 15 |
| `getSmearingFactor` | 14 |
| `addBJetRegressionComponents` | 12 |
| `updateTagEfficiency` | 11 |
| `updateTagScaleFactor` | 10 |
| `updateC2Beta1` | 10 |
| `updateD2Beta1` | 10 |
| `getNormalizedCaloMassWeight` | 10 |

The three highest scores match the [X-Ray results](2026-12-30-hotspots-xray.md). X-Ray recorded 11 changes for `initialize`, 9 for `buildUncertaintyComponent` and 5 for `applyCorrection`. Cyclomatic complexity measures independent paths through the method. It does not count defects or directly measure testing effort.

CodeScene recommends examining the Complex Conditional findings first.

## Complex Conditional

The expanded Virtual Code Review reports 11 complex conditional expressions across four methods. Each row gives the line reference shown by CodeScene for that method. The review does not list a separate line for every expression.

| Method | Line reference | Complex expressions | Method CC |
|---|---:|---:|---:|
| `buildUncertaintyComponent` | 1106 | 4 | 77 |
| `initialize` | 516 | 3 | 103 |
| `updateD2Beta1` | 2951 | 2 | 10 |
| `updateC2Beta1` | 3005 | 2 | 10 |

All four also appear in the Complex Method list. The first two account for 7 of 11 flagged expressions (63.6%). A higher method complexity does not necessarily imply more complex expressions. For example, `applyCorrection` has CC 52 but no Complex Conditional entry.

CodeScene suggests naming the decision rule in a separate function or, for simpler cases, storing its result in a clearly named variable. This can clarify intent. The review does not quantify the effect on Code Health or cyclomatic complexity.

## Code Duplication

The expanded CodeScene review for `Root/JetUncertaintiesTool.cxx` lists 24 functions with similar structure. This represents 25.3% of the 95 functions counted by the review. It does not measure duplicated lines or identify 24 pairs. The screenshot gives no pairings or similarity percentages.

The following entries preserve the displayed order. The common `JetUncertaintiesTool::` prefix is omitted. The two entries labelled `ATLAS_NOT_THREAD_SAFE` cannot be distinguished by name in this view.

| Entry | Displayed name | Also flagged for complexity |
|---:|---|---|
| 1 | `setScaleToMeV` | — |
| 2 | `setScaleToGeV` | — |
| 3 | `getRefMu` | — |
| 4 | `getRefNPV` | — |
| 5 | `getComponentName` | — |
| 6 | `getComponentDesc` | — |
| 7 | `getComponentCategory` | — |
| 8 | `getComponentIsReducible` | — |
| 9 | `getValidity` | — |
| 10 | `getUncertainty` | — |
| 11 | `getValidUncertainty` | — |
| 12 | `getNormalizedCaloMassWeight` | Complex Method |
| 13 | `getNormalizedTAMassWeight` | — |
| 14 | `ATLAS_NOT_THREAD_SAFE` | — |
| 15 | `ATLAS_NOT_THREAD_SAFE` | — |
| 16 | `updateSplittingScale12` | — |
| 17 | `updateSplittingScale23` | — |
| 18 | `updateTau21` | — |
| 19 | `updateTau32` | — |
| 20 | `updateTau21WTA` | Complex Method |
| 21 | `updateTau32WTA` | Complex Method |
| 22 | `updateD2Beta1` | Complex Method and Complex Conditional |
| 23 | `updateC2Beta1` | Complex Method and Complex Conditional |
| 24 | `updateQw` | — |

Five named methods also appear under Complex Method. Two of these, `updateD2Beta1` and `updateC2Beta1`, each have cyclomatic complexity 10 and two flagged conditional expressions. They merit comparison to determine whether they implement a shared rule or distinct calculations. The findings alone do not establish that these two methods match each other or that merging them would preserve scientific behaviour.

The [X-Ray review](2026-12-30-hotspots-xray.md) found no significant internal change coupling. Structural similarity and repeated changes in the same revisions are separate observations.

## Large Method

The Virtual Code Review on 30 December 2026 flags four of 95 functions (4.2%) above its recommended C++ maximum of 70 lines. The excess uses the review's own counts. CC denotes cyclomatic complexity.

| Method | Review lines | Lines over 70 | CC | X-Ray lines | X-Ray changes |
|---|---:|---:|---:|---:|---:|
| `initialize` | 390 | 320 | 103 | 568 | 11 |
| `buildUncertaintyComponent` | 251 | 181 | 77 | 301 | 9 |
| `applyCorrection` | 153 | 83 | 52 | 178 | 5 |
| `addUncertaintyComponent` | 82 | 12 | 20 | — | — |

Dashes indicate that the available [X-Ray excerpt](2026-12-30-hotspots-xray.md) did not show that row. The first three methods total 794 review lines and 1,047 X-Ray lines. The counting difference remains unresolved. Their length relative to the 2,327-line file cannot be established reliably from these figures.

All four methods also appear under Complex Method and Bumpy Road. The first two remain priorities for inspection given their complexity and recorded changes. CodeScene recommends looking for a section that performs a distinct task and giving it a clearly named function. A comment followed by a conditional can help locate such a section. Splitting at arbitrary line counts can make the logic harder to follow.
