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

CodeScene recommends examining four separately reported complex conditionals first. A complex conditional concerns an individual decision expression, whereas Complex Method measures the whole method. The report shown here does not locate all four expressions or establish how much the scores would change after refactoring.
