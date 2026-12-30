# JetUncertainties CodeScene results, 30 December 2026

CodeScene project 88825 uses the main branch of ventersdorp/JetUncertainties. The exact analysed commit IDs were unavailable. Times are UTC. The hotspot window was one year.

| Measure | Original | With headers |
|---|---:|---:|
| Inventory snapshot | 00:12:41 | 00:48:39 |
| Files | 151 | 179 |
| .h files | 0 | 28 |
| Files under analysis/ | 0 | 0 |
| Dashboard lines of code | 23,321 | 25,526 |
| Sum of file inventory lines | 22,955 | 24,857 |
| Dashboard Average Code Health | 6.7 | 6.9 |
| Dashboard Hotspot Code Health | 3.0 | 3.3 |
| Prioritized Technical Debt | Insufficient data | Insufficient data |

Removing `*.h` from Exclude files added 27 headers in `JetUncertainties/` and one in `util/`. All 28 received Code Health scores. The remaining exclusions include `JetUncertainties/analysis/**`. All 151 original paths retained their individual line counts. The dashboard increase of 2,205 lines differs from the 1,902 lines reported for the added headers. The reason is unverified.

Use the revised run as the baseline for this scope. Average Code Health remains problematic and Hotspot Code Health remains unhealthy. The higher scores do not establish a change in source quality. Both runs include 114 files in `testingMacros/`.

## File results

Source: CodeScene explore_project_files for both snapshots and the project dashboards above. Paths are relative to the repository root. Health scores are rounded to two decimal places. A dash indicates no score available in that snapshot. Lines and hotspot status are from the revised inventory.

| File | Lines | Original health | Revised health | Hotspot |
|---|---:|---:|---:|---|
| `JetUncertainties/ClosebyUncertaintyComponent.h` | 21 | — | 10.00 | No |
| `JetUncertainties/CombinedMassUncertaintyComponent.h` | 53 | — | 10.00 | No |
| `JetUncertainties/ConfigHelper.h` | 110 | — | 10.00 | No |
| `JetUncertainties/ConstantUncertaintyComponent.h` | 26 | — | 10.00 | No |
| `JetUncertainties/CorrelationMatrix.h` | 54 | — | 10.00 | No |
| `JetUncertainties/ELogMassEtaUncertaintyComponent.h` | 22 | — | 10.00 | No |
| `JetUncertainties/ELogMassUncertaintyComponent.h` | 21 | — | 10.00 | No |
| `JetUncertainties/FFJetSmearingTool.h` | 128 | — | 10.00 | No |
| `JetUncertainties/FlavourUncertaintyComponent.h` | 65 | — | 10.00 | No |
| `JetUncertainties/Helpers.h` | 140 | — | 10.00 | No |
| `JetUncertainties/JetUncertaintiesTool.h` | 213 | — | 10.00 | Yes |
| `JetUncertainties/LargeRTopologyUncertaintyComponent.h` | 24 | — | 10.00 | No |
| `JetUncertainties/PerJetFlavourUncertaintyComponent.h` | 32 | — | 10.00 | No |
| `JetUncertainties/PileupUncertaintyComponent.h` | 51 | — | 10.00 | No |
| `JetUncertainties/PtAbsMassEtaUncertaintyComponent.h` | 22 | — | 10.00 | No |
| `JetUncertainties/PtAbsMassUncertaintyComponent.h` | 23 | — | 10.00 | No |
| `JetUncertainties/PtEtaUncertaintyComponent.h` | 21 | — | 10.00 | No |
| `JetUncertainties/PtLogPtMassForTagSFUncertaintyComponent.h` | 26 | — | 10.00 | No |
| `JetUncertainties/PtMassEtaUncertaintyComponent.h` | 22 | — | 10.00 | No |
| `JetUncertainties/PtMassUncertaintyComponent.h` | 21 | — | 10.00 | No |
| `JetUncertainties/PtUncertaintyComponent.h` | 20 | — | 10.00 | No |
| `JetUncertainties/PunchthroughUncertaintyComponent.h` | 22 | — | 10.00 | No |
| `JetUncertainties/ResolutionHelper.h` | 66 | — | 10.00 | No |
| `JetUncertainties/UncertaintyComponent.h` | 54 | — | 10.00 | No |
| `JetUncertainties/UncertaintyGroup.h` | 60 | — | 10.00 | No |
| `JetUncertainties/UncertaintyHistogram.h` | 42 | — | 10.00 | No |
| `JetUncertainties/ValidityHistogram.h` | 28 | — | 10.00 | No |
| `Root/ClosebyUncertaintyComponent.cxx` | 42 | 10.00 | 10.00 | No |
| `Root/CombinedMassUncertaintyComponent.cxx` | 424 | 7.28 | 7.28 | No |
| `Root/ConfigHelper.cxx` | 251 | 8.96 | 8.96 | Yes |
| `Root/ConstantUncertaintyComponent.cxx` | 84 | 10.00 | 10.00 | No |
| `Root/CorrelationMatrix.cxx` | 218 | 8.82 | 8.82 | No |
| `Root/ELogMassEtaUncertaintyComponent.cxx` | 42 | 10.00 | 10.00 | No |
| `Root/ELogMassUncertaintyComponent.cxx` | 35 | 10.00 | 10.00 | No |
| `Root/FFJetSmearingTool.cxx` | 662 | 4.38 | 4.38 | Yes |
| `Root/FlavourUncertaintyComponent.cxx` | 485 | 5.70 | 5.70 | No |
| `Root/Helpers.cxx` | 178 | 7.76 | 7.76 | No |
| `Root/JetHelpers.cxx` | 242 | 7.42 | 7.42 | No |
| `Root/JetUncertaintiesTool.cxx` | 2327 | 1.82 | 1.82 | Yes |
| `Root/LargeRTopologyUncertaintyComponent.cxx` | 53 | 10.00 | 10.00 | No |
| `Root/PerJetFlavourUncertaintyComponent.cxx` | 133 | 8.66 | 8.66 | No |
| `Root/PileupUncertaintyComponent.cxx` | 223 | 8.76 | 8.76 | No |
| `Root/PtAbsMassEtaUncertaintyComponent.cxx` | 38 | 10.00 | 10.00 | No |
| `Root/PtAbsMassUncertaintyComponent.cxx` | 62 | 9.84 | 9.84 | No |
| `Root/PtEtaUncertaintyComponent.cxx` | 35 | 10.00 | 10.00 | No |
| `Root/PtLogPtMassForTagSFUncertaintyComponent.cxx` | 76 | 6.79 | 6.79 | No |
| `Root/PtMassEtaUncertaintyComponent.cxx` | 38 | 10.00 | 10.00 | No |
| `Root/PtMassUncertaintyComponent.cxx` | 35 | 10.00 | 10.00 | No |
| `Root/PtUncertaintyComponent.cxx` | 32 | 10.00 | 10.00 | No |
| `Root/PunchthroughUncertaintyComponent.cxx` | 45 | 10.00 | 10.00 | No |
| `Root/ResolutionHelper.cxx` | 427 | 6.90 | 6.90 | No |
| `Root/UncertaintyComponent.cxx` | 248 | 8.27 | 8.27 | No |
| `Root/UncertaintyEnum.cxx` | 548 | 5.72 | 5.72 | No |
| `Root/UncertaintyGroup.cxx` | 311 | 7.26 | 7.26 | No |
| `Root/UncertaintyHistogram.cxx` | 333 | 7.10 | 7.10 | No |
| `Root/UncertaintySet.cxx` | 196 | 8.28 | 8.28 | No |
| `Root/ValidityHistogram.cxx` | 336 | 9.08 | 9.08 | No |
| `testingMacros/atlasstyle/AtlasLabels.C` | 91 | 9.69 | 9.69 | No |
| `testingMacros/atlasstyle/AtlasStyle.C` | 59 | 10.00 | 10.00 | No |
| `testingMacros/code/CompareCorrelations.C` | 370 | 7.32 | 7.32 | No |
| `testingMacros/code/MakeMultijetPlots_Njets.C` | 91 | 8.90 | 8.90 | No |
| `testingMacros/code/MakeMultijetPlots.C` | 92 | 8.90 | 8.90 | No |
| `testingMacros/code/MakeUJUncertaintyPlots.C` | 272 | 7.81 | 7.81 | No |
| `testingMacros/code/MakeUncertaintyPlots.C` | 292 | 6.97 | 6.97 | No |
| `testingMacros/code/ProduceJESUncPlots.C` | 69 | 9.03 | 9.03 | No |
| `testingMacros/code/ProduceJESUncPlotsByCategory.C` | 103 | 8.80 | 8.80 | No |
| `testingMacros/code/ProduceReductionPlots.C` | 385 | 5.51 | 5.51 | No |
| `testingMacros/code/PropagateJES.C` | 216 | 8.17 | 8.17 | No |
| `testingMacros/code/StressTest.C` | 57 | 10.00 | 10.00 | No |
| `testingMacros/code/test-UJU.cpp` | 156 | 9.39 | 9.39 | No |
| `testingMacros/CommonScripts/BandUtils.py` | 237 | 7.62 | 7.62 | No |
| `testingMacros/CommonScripts/FormattingUtils.py` | 276 | 6.57 | 6.57 | No |
| `testingMacros/CommonScripts/JESUncertainty_GraphUtils.py` | 202 | 8.82 | 8.82 | No |
| `testingMacros/CommonScripts/JESUncertainty_RatioUtils.py` | 203 | 8.16 | 8.16 | No |
| `testingMacros/CommonScripts/prettyPalette.py` | 24 | 10.00 | 10.00 | No |
| `testingMacros/CommonScripts/RatioUtils.py` | 118 | 8.65 | 8.65 | No |
| `testingMacros/InputScripts/Final2012/ParsebJESInput.py` | 50 | 8.96 | 8.96 | No |
| `testingMacros/InputScripts/Final2012/ParseEtaIntercalInput.py` | 41 | 9.84 | 9.84 | No |
| `testingMacros/InputScripts/Final2012/ParseFlavourInput.py` | 49 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Final2012/ParseHighPtInput.py` | 47 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Final2012/ParseInputs.py` | 109 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/Final2012/ParseInsituInput.py` | 121 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Final2012/ParseNonClosureInput.py` | 49 | 9.84 | 9.84 | No |
| `testingMacros/InputScripts/Final2012/ParsePileupInput.py` | 29 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/Final2012/ParsePunchthroughInput.py` | 45 | 9.24 | 9.24 | No |
| `testingMacros/InputScripts/Final2012/ProviderHistoHelpers.py` | 145 | 8.70 | 8.70 | No |
| `testingMacros/InputScripts/ICHEP2016/MakeFileForMJB.py` | 93 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/ICHEP2016/MakeNewFileFromOldAndSubstitution.py` | 83 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/ICHEP2016/Parse2012Input.py` | 86 | 7.67 | 7.67 | No |
| `testingMacros/InputScripts/ICHEP2016/ParsebJESInput.py` | 45 | 8.96 | 8.96 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseCrossCalInput.py` | 130 | 6.35 | 6.35 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseCurrentFile.py` | 34 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseEtaIntercalInput.py` | 46 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseFlavourInput.py` | 58 | 8.51 | 8.51 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseHighPtInput.py` | 53 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseInputs.py` | 102 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseInsituInput_MJB.py` | 103 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseInsituInput.py` | 130 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/ICHEP2016/ParseNonClosureInput.py` | 61 | 8.86 | 8.86 | No |
| `testingMacros/InputScripts/ICHEP2016/ParsePileupInput.py` | 34 | 9.39 | 9.39 | No |
| `testingMacros/InputScripts/ICHEP2016/ParsePunchthroughInput.py` | 108 | 6.86 | 6.86 | No |
| `testingMacros/InputScripts/ICHEP2016/ProviderHistoHelpers.py` | 145 | 8.70 | 8.70 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/CopyJERHists.py` | 17 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/CreateNonClosureInput.py` | 21 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/MakeFileForMJB.py` | 82 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/MakeNewFileFromOldAndSubstitution.py` | 83 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/Parse2012Input.py` | 86 | 7.67 | 7.67 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParsebJESInput.py` | 50 | 8.96 | 8.96 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseCrossCalInput.py` | 130 | 6.35 | 6.35 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseCurrentFile.py` | 35 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseEtaIntercalInput_detailed.py` | 96 | 8.71 | 8.71 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseEtaIntercalInput.py` | 63 | 8.83 | 8.83 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseFlavourInput.py` | 61 | 8.51 | 8.51 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseHighPtInput.py` | 54 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseInputs_Preliminary.py` | 96 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseInputs.py` | 119 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseInsituInput_MJB.py` | 124 | 9.51 | 9.51 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseInsituInput.py` | 169 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParseNonClosureInput.py` | 66 | 8.86 | 8.86 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParsePileupInput.py` | 32 | 8.96 | 8.96 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ParsePunchthroughInput.py` | 90 | 7.66 | 7.66 | No |
| `testingMacros/InputScripts/January2018_specialStatTerms/ProviderHistoHelpers.py` | 145 | 8.70 | 8.70 | No |
| `testingMacros/InputScripts/Moriond2016/MakeFileForMJB.py` | 104 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/Moriond2016/MakeNewFileFromOldAndSubstitution.py` | 83 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/Moriond2016/Parse2012Input.py` | 86 | 7.67 | 7.67 | No |
| `testingMacros/InputScripts/Moriond2016/ParsebJESInput.py` | 51 | 8.96 | 8.96 | No |
| `testingMacros/InputScripts/Moriond2016/ParseCrossCalInput.py` | 130 | 6.35 | 6.35 | No |
| `testingMacros/InputScripts/Moriond2016/ParseCurrentFile.py` | 34 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/Moriond2016/ParseEtaIntercalInput.py` | 46 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Moriond2016/ParseFlavourInput.py` | 58 | 8.51 | 8.51 | No |
| `testingMacros/InputScripts/Moriond2016/ParseHighPtInput.py` | 62 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Moriond2016/ParseInputs.py` | 103 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/Moriond2016/ParseInsituInput_MJB.py` | 121 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Moriond2016/ParseInsituInput.py` | 132 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Moriond2016/ParseNonClosureInput.py` | 57 | 8.88 | 8.88 | No |
| `testingMacros/InputScripts/Moriond2016/ParsePileupInput.py` | 34 | 9.39 | 9.39 | No |
| `testingMacros/InputScripts/Moriond2016/ParsePunchthroughInput.py` | 72 | 8.41 | 8.41 | No |
| `testingMacros/InputScripts/Moriond2016/ProviderHistoHelpers.py` | 145 | 8.70 | 8.70 | No |
| `testingMacros/InputScripts/Prerec2012/MakeFileForMJB.py` | 104 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/Prerec2012/MakeFileForReductions.py` | 72 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/Prerec2012/MakeNewFileFromOldAndSubstitution.py` | 87 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/Prerec2012/Parse2012Input.py` | 86 | 7.67 | 7.67 | No |
| `testingMacros/InputScripts/Prerec2012/ParsebJESInput.py` | 50 | 8.96 | 8.96 | No |
| `testingMacros/InputScripts/Prerec2012/ParseCrossCalInput.py` | 130 | 6.35 | 6.35 | No |
| `testingMacros/InputScripts/Prerec2012/ParseCurrentFile.py` | 35 | 10.00 | 10.00 | No |
| `testingMacros/InputScripts/Prerec2012/ParseEtaIntercalInput.py` | 43 | 9.84 | 9.84 | No |
| `testingMacros/InputScripts/Prerec2012/ParseFlavourInput.py` | 58 | 8.51 | 8.51 | No |
| `testingMacros/InputScripts/Prerec2012/ParseHighPtInput.py` | 47 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Prerec2012/ParseInputs.py` | 143 | 9.69 | 9.69 | No |
| `testingMacros/InputScripts/Prerec2012/ParseInsituInput.py` | 121 | 9.54 | 9.54 | No |
| `testingMacros/InputScripts/Prerec2012/ParseNonClosureInput.py` | 58 | 8.88 | 8.88 | No |
| `testingMacros/InputScripts/Prerec2012/ParsePileupInput.py` | 33 | 9.39 | 9.39 | No |
| `testingMacros/InputScripts/Prerec2012/ParsePunchthroughInput.py` | 45 | 9.24 | 9.24 | No |
| `testingMacros/InputScripts/Prerec2012/ProviderHistoHelpers.py` | 145 | 8.70 | 8.70 | No |
| `testingMacros/python_scripts/AddEmptyComponent.py` | 64 | 10.00 | 10.00 | No |
| `testingMacros/python_scripts/AtlasStyleMacro.py` | 64 | 10.00 | 10.00 | No |
| `testingMacros/python_scripts/ChangeHistoRange.py` | 194 | 7.33 | 7.33 | No |
| `testingMacros/python_scripts/CombineRootAndConfigFilesAfterReduction.py` | 194 | 8.42 | 8.42 | No |
| `testingMacros/python_scripts/CombineRootFiles.py` | 53 | 10.00 | 10.00 | No |
| `testingMacros/python_scripts/CompareRootFiles.py` | 35 | 10.00 | 10.00 | No |
| `testingMacros/python_scripts/ConvertOldHistosToNewHistos.py` | 60 | 9.39 | 9.39 | No |
| `testingMacros/python_scripts/ConvertOldUJHistosToNewHistos.py` | 128 | 7.73 | 7.73 | No |
| `testingMacros/python_scripts/CorrelationMatrixHelpers.py` | 546 | 2.22 | 2.22 | No |
| `testingMacros/python_scripts/ExtractComponent.py` | 26 | 10.00 | 10.00 | No |
| `testingMacros/python_scripts/MakeTH3DFromTH2Ds.py` | 95 | 9.69 | 9.69 | No |
| `testingMacros/python_scripts/PlotHelpers.py` | 219 | 6.17 | 6.17 | No |
| `testingMacros/python_scripts/StripComponent.py` | 27 | 10.00 | 10.00 | No |
| `testingMacros/python_scripts/SwapComponents.py` | 49 | 10.00 | 10.00 | No |
| `testingMacros/python_scripts/SwitchComponentName.py` | 31 | 10.00 | 10.00 | No |
| `testingMacros/random_stuff/TestJESUnc.C` | 29 | 10.00 | 10.00 | No |
| `testingMacros/run/makeStrongReductionTests.py` | 299 | 5.53 | 5.53 | No |
| `util/FFJetSmearingTool_MyExample.cxx` | 347 | 7.42 | 7.42 | Yes |
| `util/JMR_MakeUncertaintyPlots.cxx` | 421 | 6.00 | 6.00 | No |
| `util/MakeCorrelationMatrixPlots.cxx` | 393 | 4.97 | 4.97 | No |
| `util/MakeUncertaintyPlots.cxx` | 1486 | 1.63 | 1.63 | Yes |
| `util/OptionHelper.h` | 515 | — | 8.33 | No |
| `util/testBJetRegression.cxx` | 143 | 9.05 | 9.05 | No |
| `util/testResolution.cxx` | 241 | 8.54 | 8.54 | Yes |
| `util/testTool.cxx` | 149 | 8.62 | 8.62 | No |
