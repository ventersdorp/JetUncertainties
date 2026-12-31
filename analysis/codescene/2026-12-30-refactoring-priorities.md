# Refactoring priorities in JetUncertainties

CodeScene Cloud project 88825, configured branch `main`. The dashboard dates the analysis to 30 December 2026 at 00:48 UTC. The exact analysed revision is unverified.

## Technical Debt Friction

On 31 December 2026, Code → Technical Debt → Technical Debt Friction reported insufficient commit history to analyse technical debt. The dashboard had also reported insufficient data for Prioritized Technical Debt. The friction view showed the full Code Health range (1–10), a commit threshold of 0 and no path or owner filter.

CodeScene supplied no friction ranking. The system score of 6.98 (Problematic) measures Code Health. The grey map cannot establish that friction is absent. The warning provides no minimum commit count or historical window.

The [hotspot and X-Ray findings](2026-12-30-hotspots-xray.md) and [change coupling results](2026-12-30-change-coupling.md) support reviewing `Root/JetUncertaintiesTool.cxx` first. This is an interpretation of those findings. The Technical Debt Friction view could neither confirm nor challenge that priority.

## Refactoring Targets

On 31 December 2026, Code → Technical Debt → Refactoring Targets reported “No architectural components defined”. The view showed the full Code Health range (1–10), a commit threshold of 0 and no path or owner filter.

The legend distinguishes recommended refactoring targets from local refactoring opportunities. CodeScene says that local opportunities require defined architectural components and a new analysis. The warning does not explain whether any system-wide targets qualify. No recommended target is clearly marked in the visible portion of the map.

The map therefore provides no independent confirmation of the proposed first review candidate. The missing component definitions and the insufficient history reported under Technical Debt Friction are separate limitations. No configuration changes or analysis reruns were made.

## Architectural component configuration

On 31 December 2026, Configuration → Architectural Components confirmed that the project had no defined components. The diagrams on this page illustrate the feature and provide no JetUncertainties results.

The project links to the Architectural Component Editor. Before adopting a directory mapping, check whether related files belong together. For example, `Root/JetUncertaintiesTool.cxx` and `JetUncertainties/JetUncertaintiesTool.h` occupy different directories but implement and declare the same class. Separating them would make changes to that class appear across two components. No mapping has been applied.

### Repository scope in the editor

On 31 December 2026, the editor showed five directories under the repository node `JetUncertainties/` with the commit frequency filter set to zero. These were `JetUncertainties/`, `Root/`, `src/`, `testingMacros/` and `util/`. The outer name identifies the repository. The inner directory of the same name contains headers.

The editor suggested `JetUncertainties/**` at repository level. Assigning that pattern alone to one component would group all five directories together and prevent comparison between them. The editor also offers custom patterns and allows further patterns to be added to an existing component. This provides a way to group related headers and implementations. The screenshots show no component assignment.

### Implementation directory

On 31 December 2026 the editor displayed 20 named C++ files and “...and 9 other items” under `JetUncertainties/Root/`. The generated pattern was outside the screenshot.

The 20 visible files comprise 14 names ending in `UncertaintyComponent.cxx`, two tools (`JetUncertaintiesTool.cxx` and `FFJetSmearingTool.cxx`), three helpers (`ConfigHelper.cxx`, `Helpers.cxx` and `JetHelpers.cxx`) and `CorrelationMatrix.cxx`.

The earlier Sum of Couplings table identifies nine additional files under `Root/` that fit the alphabetical continuation of the listing. They are `PtUncertaintyComponent.cxx`, `PunchthroughUncertaintyComponent.cxx`, `ResolutionHelper.cxx`, `UncertaintyComponent.cxx`, `UncertaintyEnum.cxx`, `UncertaintyGroup.cxx`, `UncertaintyHistogram.cxx`, `UncertaintySet.cxx` and `ValidityHistogram.cxx`. Their correspondence to the nine hidden entries is inferred.

A single Root component would hide relationships such as the 76% by-commit coupling between `UncertaintyComponent.cxx` and `ValidityHistogram.cxx` in the component-level view. Compare the header listing before deciding which files belong together. Filename similarities alone do not establish architectural boundaries.

### Header and implementation comparison

On 31 December 2026 the editor listed 20 headers and reported 10 further items under `JetUncertainties/JetUncertainties/`. Of the 20 visible headers, 19 share a filename stem with a visible implementation in `JetUncertainties/Root/`. For example, both lists show `JetUncertaintiesTool` and `CorrelationMatrix` with their respective extensions.

The Sum of Couplings screenshots supply nine more matching stems when combined with the editor listings. These are `PtMassEtaUncertaintyComponent`, `PtUncertaintyComponent`, `PunchthroughUncertaintyComponent`, `UncertaintyComponent`, `UncertaintyEnum`, `UncertaintyGroup`, `UncertaintyHistogram`, `UncertaintySet` and `ValidityHistogram`. This establishes 28 same-name pairs across the supplied views. It does not establish that each pair changed together.

The evidence leaves `JetUncertaintiesDict.h` and `ResolutionHelper.cxx` without confirmed counterparts. One of the 30 header-directory entries remains unidentified. Do not assume it is `ResolutionHelper.h`.

For a functional analysis, keep each confirmed pair together provisionally. Separate directory components would place all 28 pairs across a boundary solely because of file layout. No component definitions were applied.

### Framework integration candidate

On 31 December 2026 the Architectural Component Editor listed one file in `JetUncertainties/src/components/`, `JetUncertainties_entries.cxx`. The screenshot covers this subdirectory only. It does not show whether `src/` contains other entries.

The path and filename suggest framework registration. The directory name alone does not establish a separate architectural responsibility. Retain the file as a candidate for framework integration and defer a separate CodeScene component until there is evidence that tracking registration changes independently would help the analysis. No mapping was applied.

### Utilities and plotting

On 31 December 2026 the editor showed eight files in `JetUncertainties/util/`. Their names suggest the following roles.

| Provisional role | Files |
|---|---|
| Plotting | `JMR_MakeUncertaintyPlots.cxx`, `MakeCorrelationMatrixPlots.cxx`, `MakeUncertaintyPlots.cxx` |
| Tests | `testBJetRegression.cxx`, `testResolution.cxx`, `testTool.cxx` |
| Usage example | `FFJetSmearingTool_MyExample.cxx` |
| Option handling | `OptionHelper.h` |

In By Commits, `Root/CorrelationMatrix.cxx` had 71% coupling with `MakeCorrelationMatrixPlots.cxx` and 62% with `MakeUncertaintyPlots.cxx` (7 and 8 average revisions respectively). Across Commits reported 54% coupling between these two plotting files (11 average revisions). These are historical associations. They do not establish a source dependency or show that all eight utilities change together.

For the first component analysis, separate plotting from tests and examples so that changes to plotting alongside the core calculations can be distinguished from changes to tests. Leave the placement of `OptionHelper.h` open pending evidence of which programs use it. Compare these groups with `testingMacros/` before saving any mapping. No CodeScene settings were changed.

### Testing macros and scientific scripts

On 31 December 2026 the editor showed seven immediate subdirectories of `testingMacros/`. The earlier Sum of Couplings table identifies input parsers under `InputScripts/`, `atlasstyle/AtlasStyle.C`, `code/MakeUncertaintyPlots.C` and `run/makeStrongReductionTests.py`. The roles of `CommonScripts/` and `random_stuff/` remain open.

The Across Commits view links two files in `python_scripts/` to each other and to a C++ plotting utility.

| File | Paired file | Coupling | Average revisions |
|---|---|---:|---:|
| `CorrelationMatrixHelpers.py` | `Make4DCorrelationMatrix.py` | 100% | 5 |
| `CorrelationMatrixHelpers.py` | `util/MakeCorrelationMatrixPlots.cxx` | 71% | 7 |
| `Make4DCorrelationMatrix.py` | `util/MakeCorrelationMatrixPlots.cxx` | 71% | 7 |

The limited revision history warrants caution. These observations support investigating a common workflow. They do not establish which program calls another or justify assigning every Python script to plotting.

### Provisional functional decomposition

Keep matching headers and implementations together. The examples below are candidates for review, not a complete set of file patterns.

| Group | Representative files or scope |
|---|---|
| Uncertainty orchestration | JetUncertaintiesTool |
| Uncertainty models | PileupUncertaintyComponent, FlavourUncertaintyComponent and other specialised models |
| Uncertainty management | UncertaintyComponent, UncertaintyGroup, UncertaintySet |
| Correlation and histograms | CorrelationMatrix, UncertaintyHistogram, ValidityHistogram |
| Configuration and helpers | ConfigHelper, Helpers, JetHelpers, UncertaintyEnum |
| Smearing and resolution | FFJetSmearingTool, ResolutionHelper |
| Scientific visualisation | C++ plotting utilities, plotting macros and the two Python correlation scripts above |
| Input preparation | Input parsers under `testingMacros/InputScripts/` |
| Tests and examples | Test programs and example in `util/`, plus `testingMacros/run/makeStrongReductionTests.py` |

For a functional view, grouping the Python and C++ plotting files together makes their co-change internal to visualisation. Retain the file-level results above to study cross-language maintenance. Check the remaining Python filenames before extending this grouping. Framework registration, dictionary and option headers, and files with unclear roles remain unassigned in this proposal. No CodeScene configuration was changed.

### Python scripts and the AC07 boundary

On 31 December 2026 the editor listed 16 files in `JetUncertainties/testingMacros/python_scripts/`. A directory-wide rule for AC07 (Scientific Visualisation) would include 12 scripts for which the available evidence does not establish a plotting role. Use four individual paths for the proposed mapping, pending review.

| Candidate role | Count | Evidence and proposed treatment |
|---|---:|---|
| Correlation workflow | 2 | Include `CorrelationMatrixHelpers.py` and `Make4DCorrelationMatrix.py` provisionally. Each has 71% Across Commits coupling with the C++ correlation plotting utility. This supports a shared maintenance workflow but does not establish that either script renders plots. |
| Plotting support | 2 | Include `AtlasStyleMacro.py` and `PlotHelpers.py` on filename evidence alone. |
| Component manipulation | 5 | Review `AddEmptyComponent.py`, `ExtractComponent.py`, `StripComponent.py`, `SwapComponents.py` and `SwitchComponentName.py` for AC08 (Input Preparation). |
| Histogram transformation | 4 | Review `ChangeHistoRange.py`, both histogram conversion scripts and `MakeTH3DFromTH2Ds.py` for AC08. |
| File combination | 2 | Review `CombineRootFiles.py` and `CombineRootAndConfigFilesAfterReduction.py` for AC08. Their position in the workflow remains uncertain. |
| File comparison | 1 | Leave `CompareRootFiles.py` unassigned until its use for validation or data preparation is clear. |

The four AC07 candidates are a working proposal. No source files were inspected or changed and no CodeScene patterns were saved in this step.

### AC08 input preparation

On 31 December 2026 the editor showed five immediate subdirectories under `JetUncertainties/testingMacros/InputScripts/`. The earlier Sum of Couplings table provides examples for three of them.

| Directory | Evidence from the supplied views |
|---|---|
| `Final2012/` | 10 files shown, including nine parsers and `ProviderHistoHelpers.py` |
| `ICHEP2016/` | `ParsePileupInput.py` and `ParseInputs.py` |
| `January2018_specialStatTerms/` | 21 entries, with 14 parsers and six other Python scripts visible. One name is hidden. |
| `Moriond2016/` | `ParsebJESInput.py` |
| `Prerec2012/` | `ParsePileupInput.py`, `ParseInputs.py` and `ParsebJESInput.py` |

Repeated parser names support grouping these scripts by input preparation across years. The names do not establish code duplication or joint changes. Keep AC08 as one provisional component. The two editor listings for `Final2012/` and `January2018_specialStatTerms/` share eight visible filenames. These are `ParseEtaIntercalInput.py`, `ParseFlavourInput.py`, `ParseHighPtInput.py`, `ParseInputs.py`, `ParseInsituInput.py`, `ParseNonClosureInput.py`, `ParsePileupInput.py` and `ParsePunchthroughInput.py`.

The 2018 listing also includes `CreateNonClosureInput.py`, `CopyJERHists.py` and two high-pt calculation scripts. A parser-only rule would omit these potential input preparation steps. Preview `JetUncertainties/testingMacros/InputScripts/**` for AC08 and review its matches before saving. This proposal covers the five folders, including the unidentified entry. The evidence for three folders comes from selected coupling rows, so individual file roles remain provisional.

The 11 transformation and combination scripts identified under `python_scripts/` remain candidates. Include a script in AC08 if it prepares inputs for the uncertainty calculations. A script that processes results after a calculation may serve a different purpose. The directory listing alone cannot resolve this distinction. No component patterns were saved.

### AC08 assignment verified in the editor

On 31 December 2026 at 13:59 the Architectural Component Editor showed `JetUncertainties/testingMacros/InputScripts/**` assigned to `AC08 - Input Preparation`. With the commit frequency filter at zero, the Files panel marked all five immediate directories as matches: `Final2012`, `ICHEP2016`, `January2018_specialStatTerms`, `Moriond2016` and `Prerec2012`.

This confirms the directory mapping. The pattern does not include sibling directory `python_scripts/`. The screenshot provides neither a matched file count nor component metrics from a subsequent analysis.

### AC01 header assignment

On 31 December 2026 at 14:04 the editor showed `JetUncertainties/JetUncertainties/JetUncertaintiesTool.h` assigned to `AC01 - Uncertainty Orchestration`. All five input directories still matched AC08.

The earlier creation screen showed `JetUncertainties/Root/JetUncertaintiesTool.cxx` in the custom pattern field. The subsequent screenshot shows only the header in that field. The subsequent component list confirms both AC01 paths together.

### Component list verification

On 31 December 2026 the editor displayed two components with three patterns.

| Component | Pattern |
|---|---|
| AC01 - Uncertainty Orchestration | `JetUncertainties/Root/JetUncertaintiesTool.cxx` |
| AC01 - Uncertainty Orchestration | `JetUncertainties/JetUncertainties/JetUncertaintiesTool.h` |
| AC08 - Input Preparation | `JetUncertainties/testingMacros/InputScripts/**` |

The two AC01 patterns group the implementation and header across directories. Neither overlaps the AC08 tree. After submission, the JetUncertainties configuration page displayed “Project updated successfully!” and reported two architectural components at 14:06 on 31 December 2026. This confirms the save. The preceding editor view supplies the names and patterns above. The confirmation page provides no new component metrics or refactoring recommendations.

### AC02 wildcard check before assignment

The editor showed the candidate `JetUncertainties/Root/*UncertaintyComponent.cxx` with no component selected. A local Python fnmatch check against the 29 Root filenames reconstructed above matched 17 files, including `UncertaintyComponent.cxx`, reserved for AC03. Requiring at least one prefix character with `JetUncertainties/Root/?*UncertaintyComponent.cxx` matched the 16 specialised implementations and excluded the base file.

[CodeScene glob documentation](https://docs.enterprise.codescene.io/versions/4.4.1/configuration/projects.html) describes the single-character wildcard. The counts are predictions from the filename check. Verify the revised pattern in the editor before updating the project.

### AC02 draft in the editor

On 31 December 2026 at 20:57–20:58 the editor displayed `JetUncertainties/Root/?*UncertaintyComponent.cxx` as the sole pattern under `AC02 - Uncertainty Models`. The AC01 and AC08 patterns were unchanged. The Files panel was at System level. The screenshots do not establish which implementation files matched, whether the base file was excluded or whether AC02 was saved. No header pattern was listed for AC02.

### AC02 editor checks and save

On 31 December 2026 at 21:03, the filtered list showed 16 fully visible AC02 matches, including `PtMassUncertaintyComponent.cxx`. A further row for `PunchthroughUncertaintyComponent.cxx` showed a partial match annotation. The earlier estimate of 16 specialised implementations should therefore not be used as a verified total. The selected base file `UncertaintyComponent.cxx` showed no component assignment, consistent with reserving it for AC03.

At 21:06 the editor listed both patterns under `AC02 - Uncertainty Models`.

| File type | Pattern |
|---|---|
| Implementation | `JetUncertainties/Root/?*UncertaintyComponent.cxx` |
| Header | `JetUncertainties/JetUncertainties/?*UncertaintyComponent.h` |

At 21:07 the configuration page reported three architectural components, up from two after AC01 and AC08. Together the screenshots support the AC02 save. The header matches and component-level analysis results remain unverified.

### AC03 configuration and save

On 31 December 2026 at 21:11, the editor listed six explicit paths under `AC03 - Uncertainty Management`.

| Implementation | Header |
|---|---|
| `JetUncertainties/Root/UncertaintyComponent.cxx` | `JetUncertainties/JetUncertainties/UncertaintyComponent.h` |
| `JetUncertainties/Root/UncertaintyGroup.cxx` | `JetUncertainties/JetUncertainties/UncertaintyGroup.h` |
| `JetUncertainties/Root/UncertaintySet.cxx` | `JetUncertainties/JetUncertainties/UncertaintySet.h` |

AC03 includes the base class. The AC02 patterns require a prefix before `UncertaintyComponent`, so they exclude both base-class files. At 21:12 the configuration page confirmed a successful update and showed four architectural components, up from three. The screenshots establish the configuration change. They provide no new component metrics.

### AC04 configuration and save

At 21:15 on 31 December 2026, the editor listed six paths under `AC04 - Correlation and Histograms`.

| Implementation | Header |
|---|---|
| `JetUncertainties/Root/CorrelationMatrix.cxx` | `JetUncertainties/JetUncertainties/CorrelationMatrix.h` |
| `JetUncertainties/Root/UncertaintyHistogram.cxx` | `JetUncertainties/JetUncertainties/UncertaintyHistogram.h` |
| `JetUncertainties/Root/ValidityHistogram.cxx` | `JetUncertainties/JetUncertainties/ValidityHistogram.h` |

At 21:16 CodeScene displayed “Project updated successfully!” and reported five architectural components, up from four. The explicit paths keep the correlation calculation separate from the plotting utility `util/MakeCorrelationMatrixPlots.cxx`. The confirmation page provides no component-level measurements.

### AC05 configuration and save

At 21:19 on 31 December 2026, the editor listed eight explicit paths under `AC05 - Configuration and Helpers`.

| Implementation | Header |
|---|---|
| `JetUncertainties/Root/ConfigHelper.cxx` | `JetUncertainties/JetUncertainties/ConfigHelper.h` |
| `JetUncertainties/Root/Helpers.cxx` | `JetUncertainties/JetUncertainties/Helpers.h` |
| `JetUncertainties/Root/JetHelpers.cxx` | `JetUncertainties/JetUncertainties/JetHelpers.h` |
| `JetUncertainties/Root/UncertaintyEnum.cxx` | `JetUncertainties/JetUncertainties/UncertaintyEnum.h` |

The configuration page then reported six architectural components, up from five. This confirms the AC05 save. The screenshots do not show individual file matches or new analysis results.

### AC06 path check

A read-only GitHub check on `main` confirmed that both proposed pairs exist. This resolves the earlier uncertainty about the header in the repository. Whether CodeScene includes it in the analysed revision remains to be checked.

| Repository path | Git blob SHA |
|---|---|
| `JetUncertainties/ResolutionHelper.h` | `f4c9190a1bdb07a591c9995fd37d08b74f0d39e3` |
| `Root/ResolutionHelper.cxx` | `d12356f2a446fa223bab6024bfaf5a695cc1bb82` |
| `JetUncertainties/FFJetSmearingTool.h` | `32f0e8555ffaee3087af1cd4d9972f35eef719d2` |
| `Root/FFJetSmearingTool.cxx` | `301329454111a2c2222b41778c90a5b933fe15ed` |

### AC06 configuration and save

At 21:23 on 31 December 2026, the editor listed four paths under `AC06 - Smearing and Resolution`.

| Implementation | Header |
|---|---|
| `JetUncertainties/Root/FFJetSmearingTool.cxx` | `JetUncertainties/JetUncertainties/FFJetSmearingTool.h` |
| `JetUncertainties/Root/ResolutionHelper.cxx` | `JetUncertainties/JetUncertainties/ResolutionHelper.h` |

At 21:24 CodeScene confirmed a successful update and reported seven architectural components. This confirms the save. The configuration page does not report file matches or new analysis results.

### AC07 candidate review

A read-only review of nine files on GitHub at [revision b167bd8](https://github.com/ventersdorp/JetUncertainties/tree/b167bd818e2d496cc71a5b658e38aa8a7a42cadb) supports the following initial grouping. Paths below are repository-relative. Prefix each with `JetUncertainties/` in CodeScene.

| File | Evidence for inclusion |
|---|---|
| `util/MakeUncertaintyPlots.cxx` | Draws uncertainty graphs and includes OptionHelper.h. |
| `util/JMR_MakeUncertaintyPlots.cxx` | Draws resolution uncertainty histograms on a ROOT canvas. |
| `util/MakeCorrelationMatrixPlots.cxx` | Draws correlation histograms. |
| `testingMacros/code/MakeUncertaintyPlots.C` | Draws uncertainty bands and applies ATLAS styling. |
| `testingMacros/atlasstyle/AtlasStyle.C` | Defines SetAtlasStyle. |
| `testingMacros/python_scripts/AtlasStyleMacro.py` | Defines SetAtlasStyle and ATLASLabel. |
| `testingMacros/python_scripts/PlotHelpers.py` | Sets palettes and draws text. |
| `testingMacros/python_scripts/CorrelationMatrixHelpers.py` | Draws 4D histograms and prints the canvas. |
| `testingMacros/python_scripts/Make4DCorrelationMatrix.py` | Creates and prints the correlation matrix canvas. |

The two Python correlation scripts directly support plotting. Their inclusion therefore has evidence beyond co-change. This initial list does not establish coverage of all macros. Keep `util/OptionHelper.h` separate pending a check of its other consumers.

### AC07 configuration and save

At 21:33 on 31 December 2026, the editor showed all nine paths from the preceding review under `AC07 - Scientific Visualisation`, each prefixed with `JetUncertainties/`. The eight plotting paths temporarily entered under AC08 had been removed from that component. `AC08 - Input Preparation` retained only `JetUncertainties/testingMacros/InputScripts/**`. The configuration page then confirmed a successful update and reported eight components. This confirms the save, leaving file coverage for the subsequent audit.

### AC09 candidate review

Inspection of [revision 9c446ed](https://github.com/ventersdorp/JetUncertainties/tree/9c446edc2eb93962c3cfad0d9cea7136e82ad9c5) supports five explicit paths for `AC09 - Tests and Examples`. These files were read without running the programs or submitting jobs.

| Proposed CodeScene path | Observed role |
|---|---|
| `JetUncertainties/util/testBJetRegression.cxx` | Exercises the B-jet regression settings. |
| `JetUncertainties/util/testResolution.cxx` | Exercises jet corrections and retrieves uncertainties. |
| `JetUncertainties/util/testTool.cxx` | Initialises the tool and applies corrections. |
| `JetUncertainties/util/FFJetSmearingTool_MyExample.cxx` | Demonstrates how to initialise and apply the smearing tool. |
| `JetUncertainties/testingMacros/run/makeStrongReductionTests.py` | Generates alternative configurations and supports batch submission for reduction studies. |

Both `util/testResolution.cxx` and the AC07 utility `util/MakeUncertaintyPlots.cxx` include `OptionHelper.h`. Leave this shared header unassigned for the coverage audit. The proposed paths avoid the AC07 plotting utilities and the AC08 input tree.

### AC09 save and preliminary coverage audit

On 31 December 2026 at 21:40 the editor showed the five AC09 paths above. CodeScene confirmed a successful update and reported nine architectural components.

The following counts reconstruct the 43 patterns from the editor screenshots. They predict matches before reanalysis. The CodeScene file inventory for project 88825 is dated 30 December 2026 at 00:48:39 UTC and predates the configuration. All 179 returned paths occur in the local comparison set. The earlier map displayed 192 files. Equal counts alone cannot establish identical membership or revision.

For the local comparison, use Git tree `bf6ab05c997284cf82d651a204b71d3e69ca5487` under `Root/`, `JetUncertainties/`, `src/`, `util/` and `testingMacros/`, retaining .cxx, .cpp, .C, .h and .py files. Remove the repository prefix once from CodeScene paths. Match exact paths case-sensitively, require a non-empty filename prefix for AC02 and match the InputScripts subtree recursively for AC08. Count each matching path once per component.

| Component | Patterns | Local source files | CodeScene inventory |
|---|---:|---:|---:|
| AC01 | 2 | 2 | 2 |
| AC02 | 2 | 34 | 34 |
| AC03 | 6 | 6 | 5 |
| AC04 | 6 | 6 | 6 |
| AC05 | 8 | 8 | 6 |
| AC06 | 4 | 4 | 4 |
| AC07 | 9 | 9 | 8 |
| AC08 | 1 | 82 | 78 |
| AC09 | 5 | 5 | 5 |
| Assigned | 43 | 156 of 192 (81.25%) | 148 of 179 (82.68%) |
| Unassigned | | 36 | 31 |
| Assigned to multiple components | | 0 | 0 |

All 43 patterns match locally. Four exact paths have no match in the older API inventory. The other four assigned paths absent from the API are covered by the AC08 wildcard. The reason for the inventory difference is unresolved.

#### Local source paths absent from the API inventory

| Path | Projected component |
|---|---|
| `JetUncertainties/JetHelpers.h` | AC05 |
| `JetUncertainties/JetUncertaintiesDict.h` | Unassigned |
| `JetUncertainties/UncertaintyEnum.h` | AC05 |
| `JetUncertainties/UncertaintySet.h` | AC03 |
| `src/components/JetUncertainties_entries.cxx` | Unassigned |
| `testingMacros/CommonScripts/atlasStyleMacro.py` | Unassigned |
| `testingMacros/InputScripts/ICHEP2016/CalculateHighPtTerm.py` | AC08 |
| `testingMacros/InputScripts/January2018_specialStatTerms/CalculateHighPtTerm.py` | AC08 |
| `testingMacros/InputScripts/January2018_specialStatTerms/CalculateHighPtTerm_noMJB.py` | AC08 |
| `testingMacros/InputScripts/Moriond2016/CalculateHighPtTerm.py` | AC08 |
| `testingMacros/atlasstyle/AtlasLabels.h` | Unassigned |
| `testingMacros/atlasstyle/AtlasStyle.h` | Unassigned |
| `testingMacros/python_scripts/Make4DCorrelationMatrix.py` | AC07 |

#### Unassigned paths common to both inventories

- `testingMacros/CommonScripts/BandUtils.py`
- `testingMacros/CommonScripts/FormattingUtils.py`
- `testingMacros/CommonScripts/JESUncertainty_GraphUtils.py`
- `testingMacros/CommonScripts/JESUncertainty_RatioUtils.py`
- `testingMacros/CommonScripts/RatioUtils.py`
- `testingMacros/CommonScripts/prettyPalette.py`
- `testingMacros/atlasstyle/AtlasLabels.C`
- `testingMacros/code/CompareCorrelations.C`
- `testingMacros/code/MakeMultijetPlots.C`
- `testingMacros/code/MakeMultijetPlots_Njets.C`
- `testingMacros/code/MakeUJUncertaintyPlots.C`
- `testingMacros/code/ProduceJESUncPlots.C`
- `testingMacros/code/ProduceJESUncPlotsByCategory.C`
- `testingMacros/code/ProduceReductionPlots.C`
- `testingMacros/code/PropagateJES.C`
- `testingMacros/code/StressTest.C`
- `testingMacros/code/test-UJU.cpp`
- `testingMacros/python_scripts/AddEmptyComponent.py`
- `testingMacros/python_scripts/ChangeHistoRange.py`
- `testingMacros/python_scripts/CombineRootAndConfigFilesAfterReduction.py`
- `testingMacros/python_scripts/CombineRootFiles.py`
- `testingMacros/python_scripts/CompareRootFiles.py`
- `testingMacros/python_scripts/ConvertOldHistosToNewHistos.py`
- `testingMacros/python_scripts/ConvertOldUJHistosToNewHistos.py`
- `testingMacros/python_scripts/ExtractComponent.py`
- `testingMacros/python_scripts/MakeTH3DFromTH2Ds.py`
- `testingMacros/python_scripts/StripComponent.py`
- `testingMacros/python_scripts/SwapComponents.py`
- `testingMacros/python_scripts/SwitchComponentName.py`
- `testingMacros/random_stuff/TestJESUnc.C`
- `util/OptionHelper.h`

All 30 local Root implementations are covered. Review dictionary and registration files separately from shared option handling. Inspect remaining scripts and macros by responsibility before extending the mapping. A blanket testingMacros rule would overlap AC07, AC08 and AC09. No reanalysis was triggered.

### Responsibility review of the 36 unassigned files

Static review of [the local baseline](https://github.com/ventersdorp/JetUncertainties/tree/bf6ab05c997284cf82d651a204b71d3e69ca5487) supports 34 additions to the nine saved components. No programs were run. The table gives proposed CodeScene paths, each to be added separately. The last two rows document deliberate exceptions.

| Destination | Exact path | Source evidence |
|---|---|---|
| AC05 | `JetUncertainties/util/OptionHelper.h` | Supplies options to MakeUncertaintyPlots.cxx and testResolution.cxx. |
| AC07 | `JetUncertainties/testingMacros/CommonScripts/BandUtils.py` | Builds variation bands from graphs. |
| AC07 | `JetUncertainties/testingMacros/CommonScripts/FormattingUtils.py` | Formats, rescales and draws graphs. |
| AC07 | `JetUncertainties/testingMacros/CommonScripts/JESUncertainty_GraphUtils.py` | Filters low-statistics graph points and converts graph data. |
| AC07 | `JetUncertainties/testingMacros/CommonScripts/JESUncertainty_RatioUtils.py` | Computes graph ratios and variation envelopes. |
| AC07 | `JetUncertainties/testingMacros/CommonScripts/RatioUtils.py` | Builds ratio and delta graphs. |
| AC07 | `JetUncertainties/testingMacros/CommonScripts/atlasStyleMacro.py` | Sets ROOT pad and graph style. |
| AC07 | `JetUncertainties/testingMacros/CommonScripts/prettyPalette.py` | Creates a gradient colour palette. |
| AC07 | `JetUncertainties/testingMacros/atlasstyle/AtlasLabels.C` | Draws labels and annotations. |
| AC07 | `JetUncertainties/testingMacros/atlasstyle/AtlasLabels.h` | Declares the label functions. |
| AC07 | `JetUncertainties/testingMacros/atlasstyle/AtlasStyle.h` | Declares ROOT styling functions. |
| AC07 | `JetUncertainties/testingMacros/code/CompareCorrelations.C` | Computes correlations and prints comparison canvases. |
| AC07 | `JetUncertainties/testingMacros/code/MakeMultijetPlots.C` | Plots multijet uncertainties. |
| AC07 | `JetUncertainties/testingMacros/code/MakeMultijetPlots_Njets.C` | Plots multijet uncertainties by jet count. |
| AC07 | `JetUncertainties/testingMacros/code/MakeUJUncertaintyPlots.C` | Draws large-jet uncertainty curves. |
| AC07 | `JetUncertainties/testingMacros/code/ProduceJESUncPlots.C` | Writes component and total uncertainty graphs. |
| AC07 | `JetUncertainties/testingMacros/code/ProduceJESUncPlotsByCategory.C` | Writes category-specific ROOT graphs. |
| AC07 | `JetUncertainties/testingMacros/code/ProduceReductionPlots.C` | Draws reduction comparisons. |
| AC07 | `JetUncertainties/testingMacros/code/PropagateJES.C` | Propagates JES variations and prints comparison plots. |
| AC07 | `JetUncertainties/testingMacros/code/test-UJU.cpp` | Produces slice PDFs and optionally diagnoses gamma-jet shifts. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/AddEmptyComponent.py` | Writes placeholder component histograms. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/ChangeHistoRange.py` | Rewrites histogram ranges. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/CombineRootAndConfigFilesAfterReduction.py` | Combines ROOT and configuration files after reduction for subsequent use. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/CombineRootFiles.py` | Merges histograms and checks duplicate keys. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/ConvertOldHistosToNewHistos.py` | Converts legacy histograms. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/ConvertOldUJHistosToNewHistos.py` | Converts legacy histograms and writes validity histograms. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/ExtractComponent.py` | Extracts a named component to a ROOT file. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/MakeTH3DFromTH2Ds.py` | Assembles 3D histograms from 2D inputs. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/StripComponent.py` | Removes components when rewriting a ROOT file. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/SwapComponents.py` | Replaces or adds component histograms. |
| AC08 | `JetUncertainties/testingMacros/python_scripts/SwitchComponentName.py` | Renames histogram keys. |
| AC09 | `JetUncertainties/testingMacros/code/StressTest.C` | Reads an event tree and prints per-jet uncertainties. |
| AC09 | `JetUncertainties/testingMacros/python_scripts/CompareRootFiles.py` | Reports missing keys and writes differences exceeding 1e-4 in magnitude. |
| AC09 | `JetUncertainties/testingMacros/random_stuff/TestJESUnc.C` | Exercises an uncertainty lookup and prints the result. |
| Framework exception | `JetUncertainties/JetUncertainties/JetUncertaintiesDict.h` | Includes both tool headers for the ROOT dictionary. |
| Framework exception | `JetUncertainties/src/components/JetUncertainties_entries.cxx` | Registers both tools with DECLARE_COMPONENT. |

Assign by primary use. AC05 includes shared option handling across the plotting and test programs. AC07 includes graph preparation as well as rendering. In particular, the active main routine of test-UJU.cpp produces plots. AC08 includes transformations that prepare reusable ROOT inputs. CompareRootFiles.py instead checks agreement, so it belongs with validation in AC09. These are proposed analytical boundaries, not claims about runtime dependencies.

The CMake component and dictionary targets, the dictionary header and selection.xml link both registration files to JetUncertaintiesTool and CP::FFJetSmearingTool. Assigning them exclusively to AC01 or AC06 would obscure that shared role. Keep both visible as framework exceptions unless a separate integration analysis is needed. Neither occurs in the older MCP inventory.

#### Projected counts after adding 34 exact paths

| Component | Saved patterns | Proposed additions | Local matched | Older MCP paths matched |
|---|---:|---:|---:|---:|
| AC01 | 2 | 0 | 2 | 2 |
| AC02 | 2 | 0 | 34 | 34 |
| AC03 | 6 | 0 | 6 | 5 |
| AC04 | 6 | 0 | 6 | 6 |
| AC05 | 8 | 1 | 9 | 7 |
| AC06 | 4 | 0 | 4 | 4 |
| AC07 | 9 | 19 | 28 | 24 |
| AC08 | 1 | 11 | 93 | 89 |
| AC09 | 5 | 3 | 8 | 8 |
| Total | 43 | 34 | 190/192 | 179/179 |

The same path test as above found 190 distinct local matches (98.96%) and 179 distinct MCP matches, with no overlaps in either set. All 77 proposed patterns match locally. Seven have no match in the older inventory. These are the four previously identified exact paths plus CommonScripts/atlasStyleMacro.py and the two atlasstyle headers. The 192-file denominator omits shell scripts, XML and binary data. The existing AC08 recursive rule also reaches five shell scripts and a ROOT file in the unfiltered tree. No new rules have been applied or analysed in CodeScene.

### AC05 extension

On 31 December 2026 at 21:48 the editor showed the original eight AC05 paths and `JetUncertainties/util/OptionHelper.h` as the ninth. The operator manually confirmed that the project still reported nine components after the update. The count alone cannot verify individual saved paths. The extension brings the recorded configuration to 44 patterns. The 19 additions to AC07, 11 to AC08 and three to AC09 remain proposed.

### AC07 extension

On 31 December 2026 the editor screenshots showed the nine original Scientific Visualisation patterns and all 19 proposed additions. These comprise seven files in `CommonScripts/`, three in `atlasstyle/` and nine in `code/`, all under `testingMacros/`. This brings AC07 to 28 patterns and the recorded project total to 63.

The operator manually confirmed that CodeScene still reported nine architectural components after the update. The screenshots establish the entries before saving. The component count alone cannot confirm persistence of each path or its inclusion in an analysis. Eleven AC08 additions and three AC09 additions remain proposed.

### AC08 extension

On 31 December 2026 the Input Preparation editor showed the original `JetUncertainties/testingMacros/InputScripts/**` rule and all eleven individual Python paths listed for AC08 in the audit. This brings AC08 to 12 patterns and the recorded project total to 74 across nine components.

The operator manually confirmed nine components after the update. The projected AC08 coverage of 93 local source files and 89 files in the earlier CodeScene inventory awaits verification by reanalysis. The three AC09 additions remain proposed.

### AC09 extension and final configuration audit (Sessions 7.28 and 7.29)

On 31 December 2026 the AC09 editor showed the five existing paths and the three audited additions (`StressTest.C`, `CompareRootFiles.py` and `TestJESUnc.C`). The operator confirmed nine components after saving. This completes the recorded configuration of 77 distinct patterns. The earlier proposals above describe intermediate states.

The audit compared the editor patterns with the Git tree at `bf6ab05c997284cf82d651a204b71d3e69ca5487` and the earlier CodeScene file inventory. Matching used case-sensitive repository-relative paths after removing the repository prefix. The AC02 prefix `?*` requires at least one character within a filename. The AC08 suffix `/**` includes all descendants.

| Component | Patterns | Git source matches | Earlier inventory matches |
|---|---:|---:|---:|
| AC01 | 2 | 2 | 2 |
| AC02 | 2 | 34 | 34 |
| AC03 | 6 | 6 | 5 |
| AC04 | 6 | 6 | 6 |
| AC05 | 9 | 9 | 7 |
| AC06 | 4 | 4 | 4 |
| AC07 | 28 | 28 | 24 |
| AC08 | 12 | 93 | 89 |
| AC09 | 8 | 8 | 8 |
| Total | 77 | 190 of 192 | 179 of 179 |

Every pattern matched at least one Git source file. No file matched multiple patterns in either inventory. The two deliberate exceptions are `JetUncertainties/JetUncertaintiesDict.h` and `src/components/JetUncertainties_entries.cxx`. The 13 Git source files absent from the earlier inventory comprise these two exceptions, seven individually mapped files and four AC08 input scripts.

CodeScene project 88825 still reports `no_components` for the analysis dated 30 December 2026 at 00:49:07 UTC. That analysis predates the editor changes. The audit supports reanalysis. Verify the nine component names, actual file counts and unmapped files against the new snapshot before interpreting component metrics.

### Session 7.30 | Architectural reanalysis, 31 December 2026

The authenticated CodeScene results for project 88825 at 22:14:52 UTC identify repository revision `30dc850`. A Git comparison with `bf6ab05` found no changes to the 192 files with extensions .C, .cpp, .cxx, .h or .py. The component inventory returned all nine expected names and zero unmapped files. All 179 distinct paths in the file inventory matched exactly one audited rule and the resulting component agreed with CodeScene in every case.

| Component | Inventory files | Component LOC | Average Code Health | Hotspots |
|---|---:|---:|---:|---:|
| AC01 - Uncertainty Orchestration | 2 | 2540 | 2.51 | 2 |
| AC02 - Uncertainty Models | 34 | 2374 | 8.34 | 0 |
| AC03 - Uncertainty Management | 5 | 911 | 8.14 | 0 |
| AC04 - Correlation and Histograms | 6 | 1011 | 8.48 | 0 |
| AC05 - Configuration and Helpers | 7 | 2220 | 7.73 | 1 |
| AC06 - Smearing and Resolution | 4 | 1283 | 6.07 | 1 |
| AC07 - Scientific Visualisation | 24 | 6567 | 5.52 | 1 |
| AC08 - Input Preparation | 89 | 7307 | 8.91 | 0 |
| AC09 - Tests and Examples | 8 | 1300 | 7.75 | 2 |

The language summary covers 192 files and 25,526 lines (39 C++, 106 Python, 47 C). Component totals cover 25,513 lines, while the 179 file records sum to 24,857 lines. The 656-line difference between component and file totals occurs in AC03 (42), AC05 (236), AC07 (182) and AC08 (196). The API does not establish individual assignments for the 13 absent paths. Zero unmapped files applies to the reported inventory. The local 190/192 figure remains a pattern-based estimate.

Average Code Health was 6.99 and Hotspot Code Health was 3.36, rounded from the API. Of seven hotspots, two also carried both reported offboarding risks. Review `Root/JetUncertaintiesTool.cxx` (1.82) and `util/MakeUncertaintyPlots.cxx` (1.63) first. CodeScene reports 46% change coupling between them. This is historical co-change evidence. It does not establish a runtime dependency. The dashboard reports insufficient history to prioritise technical debt.

### Session 7.31 | Architectural hotspots

The 31 December 2026 snapshot at 22:14:52 UTC reports seven hotspots in five components. The table combines the file inventory with CodeScene's first recommendation per file. Commits count modifications during the 12-month analysis period. Lead share measures the main author's share of added lines. CC denotes cyclomatic complexity of the named function. Recommendations are ranked within each file.

| Component | Repository path | Health / 10 | Commits | Authors | Lead share | Offboarding risk | First function (CC) |
|---|---|---:|---:|---:|---:|---|---|
| AC01 | `Root/JetUncertaintiesTool.cxx` | 1.82 | 7 | 21 | 53% | Yes | `buildUncertaintyComponent` (77) |
| AC09 | `util/FFJetSmearingTool_MyExample.cxx` | 7.42 | 6 | 7 | 71% | No | `main` (56) |
| AC01 | `JetUncertainties/JetUncertaintiesTool.h` | 10.00 | 4 | 16 | 52% | No | None returned |
| AC07 | `util/MakeUncertaintyPlots.cxx` | 1.63 | 3 | 11 | 57% | Yes | `setPileupShiftsForYear` (15) |
| AC05 | `Root/ConfigHelper.cxx` | 8.96 | 2 | 10 | 67% | No | `isGroup` (4) |
| AC06 | `Root/FFJetSmearingTool.cxx` | 4.38 | 2 | 10 | 66% | No | `applyCorrection` (45) |
| AC09 | `util/testResolution.cxx` | 8.54 | 2 | 4 | 93% | No | `test1` (31) |

#### Review order and proposed regression checks

This order is an engineering assessment based on change frequency, health, knowledge concentration and the responsibilities observed at [30dc850](https://github.com/ventersdorp/JetUncertainties/tree/30dc850b98372814084c9c0a3a8a38342e42d404). The checks below have yet to be run.

1. **AC01, component construction.** Start with [buildUncertaintyComponent](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/Root/JetUncertaintiesTool.cxx#L1041). It recursively builds calorimeter and track-assisted subcomponents. Capture the selected types, group membership, failure behaviour and numerical uncertainties for representative configurations before extracting any construction branches. Review `initialize` (CC 103) next. The implementation changes with its header (79%) and AC05's `UncertaintyEnum.cxx` (59%). Keep the header stable and compile downstream clients against it. Its 10/10 score gives no independent reason to redesign it.
2. **AC07, plotting inputs.** [setPileupShiftsForYear](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/util/MakeUncertaintyPlots.cxx#L657) chooses numerical shifts by release. Record the interaction and vertex values and output graph points for each supported release family before separating those choices from formatting. Check AC04's `CorrelationMatrix.cxx` (62% coupling) and the AC01 header (60%) when reviewing changes. The two high-risk implementations themselves show 46% coupling.
3. **AC06, correction behaviour.** Exercise [applyCorrection](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/Root/FFJetSmearingTool.cxx#L659) across mass definitions, jet topologies and systematic variations. Compare return codes and corrected kinematics. Review the configuration reader (CC 31) and `getJMSJMR` (CC 22) alongside it. Coupling is 54% with its header and 24% with the AC01 implementation.
4. **AC09, verification utilities.** Preserve command-line behaviour and systematic selection before splitting the smearing example's `main`. For `testResolution`, document a reproducible invocation and compare data and simulation outputs for relative and absolute uncertainties. Its 93% lead share merits a second reviewer. Neither utility returned coupling partners. This leaves their historical links uncertain.
5. **AC05, configuration classification.** Check `isGroup`, `isComponent` and `isCompGroup` together on valid and ambiguous configurations. The first two have CC 4 each. Prefer focused tests over structural changes. Review the enum implementation (63%) and AC02's `PerJetFlavourUncertaintyComponent.cxx` (52%) when changing classification.

Only the AC01 and AC07 implementations carry offboarding flags. CodeScene estimates 32.6% and 25.9% remaining knowledge respectively if the two leading active contributors leave. Pair a second maintainer on each numerical regression fixture and have them reproduce the reference output independently. These estimates are model outputs. Coupling percentages describe historical co-change and do not establish runtime dependencies.

### Session 7.32 | Architectural change coupling

**Review the AC01–AC05 configuration boundary first.** The AC01–AC02 boundary has the most reported pairs (17), but six of nine joint changes to `Root/ConfigHelper.cxx` and `Root/JetUncertaintiesTool.cxx` occurred in commits touching at most ten paths. This is the largest such count among the reported cross-component pairs. The tool includes the helper and constructs it at lines 585 and 607 of [JetUncertaintiesTool.cxx](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/Root/JetUncertaintiesTool.cxx#L585). Test configuration parsing, enum conversion and group construction together before separating these responsibilities.

#### Distinct file pairs by component

CodeScene project 88825, 31 December 2026 at 22:14:52 UTC. The upper triangle counts pairs once. The diagonal counts pairs within each component. Zero means no link was returned. These are counts of file pairs, not component coupling percentages.

| ID | AC01 | AC02 | AC03 | AC04 | AC05 | AC06 | AC07 | AC08 | AC09 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AC01 | 1 | 17 | 7 | 8 | 12 | 1 | 8 | 0 | 2 |
| AC02 | · | 7 | 11 | 9 | 11 | 0 | 9 | 0 | 0 |
| AC03 | · | · | 3 | 8 | 7 | 0 | 5 | 0 | 0 |
| AC04 | · | · | · | 2 | 10 | 0 | 7 | 0 | 0 |
| AC05 | · | · | · | · | 13 | 0 | 11 | 0 | 0 |
| AC06 | · | · | · | · | · | 1 | 0 | 0 | 0 |
| AC07 | · | · | · | · | · | · | 6 | 0 | 0 |
| AC08 | · | · | · | · | · | · | · | 0 | 0 |
| AC09 | · | · | · | · | · | · | · | · | 0 |

The 179 file records yielded 321 directed entries. Sorting each pair by full path and removing reciprocal duplicates left 176 pairs involving 34 paths. Of these, 143 crossed boundaries and 33 stayed within a component. At a minimum reported degree of 50%, the counts were 89 and 33. The API reports the stronger of same-commit and across-commit coupling. The [earlier filtered UI extract](2026-12-30-change-coupling.md) uses different selection criteria and cannot serve as a trend baseline.

**Inventory qualification.** Three paths absent as standalone file records appear as labelled partners in 31 pairs. These are `JetUncertainties/UncertaintyEnum.h` (AC05), `JetUncertainties/UncertaintySet.h` (AC03) and `testingMacros/python_scripts/Make4DCorrelationMatrix.py` (AC07). This supplies component evidence for three of the 13 previously unresolved paths. Restricting both ends to standalone records leaves 123 cross-component and 22 internal pairs.

#### Sensitivity to broad commits

At [30dc850](https://github.com/ventersdorp/JetUncertainties/tree/30dc850b98372814084c9c0a3a8a38342e42d404), enumerate `git log --no-merges --format=@@%h --name-only 30dc850`. For each of 93 commits, collect distinct non-empty paths. Count the commits containing both exact paths, without following renames. This independent check uses all reachable non-merge history, separate from CodeScene's percentage calculation.

| File A | File B | CodeScene | Joint commits | Joint commits with ≤10 paths |
|---|---|---:|---:|---:|
| `Root/ClosebyUncertaintyComponent.cxx` | `Root/PunchthroughUncertaintyComponent.cxx` | 100% | 5 | 0 |
| `testingMacros/python_scripts/CorrelationMatrixHelpers.py` | `testingMacros/python_scripts/Make4DCorrelationMatrix.py` | 100% | 5 | 0 |
| `JetUncertainties/UncertaintyComponent.h` | `JetUncertainties/UncertaintyHistogram.h` | 85% | 6 | 1 |
| `JetUncertainties/JetUncertaintiesTool.h` | `Root/JetUncertaintiesTool.cxx` | 79% | 16 | 8 |
| `Root/JetUncertaintiesTool.cxx` | `Root/UncertaintyEnum.cxx` | 59% | 11 | 4 |
| `Root/ConfigHelper.cxx` | `Root/JetUncertaintiesTool.cxx` | 48% | 9 | 6 |
| `Root/JetUncertaintiesTool.cxx` | `util/MakeUncertaintyPlots.cxx` | 46% | 9 | 1 |

All 143 cross-component pairs share at least one non-merge commit. Restricting commits to at most 5, 10 or 20 paths leaves 12, 39 or 79 pairs respectively. The configuration pair leads at 10 and 20 paths. At five paths no pair exceeds two shared commits. These exploratory thresholds cannot distinguish coordinated maintenance from incidental edits. Selection of pairs by CodeScene, common commits across pairs and small counts preclude a claim of statistical significance from this comparison.

#### Implications for the component boundaries

- **AC02 and AC07.** Both 100% pairs share only broad commits. The plotting script explicitly imports `CorrelationMatrixHelpers`. The equal percentage for Closeby and Punchthrough alone gives no reason to merge those models.
- **AC03 and AC04.** The 85% header link has a structural explanation. [UncertaintyComponent.h](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/JetUncertainties/UncertaintyComponent.h#L9) includes the histogram header and declares two histogram pointers. Check histogram validity and ownership when changing that interface.
- **AC01 and AC07.** The plotter includes the tool header. Only one of nine joint implementation changes survives the ten-path limit. Protect numerical output with regression fixtures while retaining separate implementations.
- **AC06, AC08 and AC09.** AC06 has one internal pair and one external link to AC01. AC08 has no returned pairs despite 89 records. Both AC09 links connect `util/testTool.cxx` to AC01. Sparse co-change cannot establish independence or test adequacy. The 143/176 share also lacks a size-adjusted baseline for judging modularity.

### Session 7.33 | Architectural refactoring register

**Decision.** Start with regression evidence for the AC01–AC05 boundary. The first production change proposed is a small extraction from component construction. Keep the public tool header stable. AC07 can proceed independently once its reference data exist. All entries are proposed and unexecuted.

This review uses the 31 December 2026 22:14:52 UTC CodeScene snapshot and [scientific baseline 30dc850](https://github.com/ventersdorp/JetUncertainties/tree/30dc850b98372814084c9c0a3a8a38342e42d404). Priorities are engineering judgements. P0 establishes the reference, P1 addresses the two unhealthy hotspots with offboarding flags, P2 covers narrower interventions and P3 requires further evidence. The 12 AC01–AC05 pairs include the configuration pair with six small joint changes in Session 7.32. This justifies testing that boundary early even though ConfigHelper scores 8.96. The 17 AC01–AC02 pairs alone do not justify merging model classes.

#### Work and acceptance criteria

| ID | Priority and scope | Depends on | Proposed change and evidence | Accept when |
|---|---|---|---|---|
| R01 | P0 · AC09 reference runs | None | Capture reproducible runs before editing each affected path. The smearing example and resolution test have lead shares of 71% and 93%. | A second maintainer can reproduce the relevant baseline using the recorded inputs and commands. A deliberately perturbed expected value fails the comparison. |
| R02 | P1 · AC05 to AC01 | R01 | Pin the classification of configuration entries before changing construction. Check uninitialised helpers, empty names, zero and non-zero group numbers, group names and invalid enums. | All three predicates, initialisation outcomes and resulting group membership match the reference for every case. Preserve observed behaviour for ambiguous entries and report any apparent defect separately. |
| R03 | P1 · AC01 and AC02 | R02 | Extract one model construction branch from `buildUncertaintyComponent` (CC 77, file health 1.82). Include combined-mass recursion in the fixtures. | Component types, order, subcomponent membership, systematic names, correction codes and uncertainties agree. The public header is unchanged and clients build. No leaks or double deletion on failed construction in the exercised paths. |
| R04 | P1 · AC01 | R03 | Separate configuration reading from registration in `initialize` (CC 103). Keep the b-jet regression gate explicit. | Invalid configurations fail as before. With the gate off both extra components are absent. With it on, the 1% transverse momentum and 2% mass shifts affect only their respective quantities in the existing regression case. |
| R05 | P1 · AC07 and AC04 | R01 | Isolate release-dependent pile-up selection in `setPileupShiftsForYear` (file health 1.63) before touching labels or plotting style. | Reference release families and an unsupported release preserve event decorations, fallback behaviour, graph coordinates, errors, binning and correlation outputs. Check labels and units separately. |
| R06 | P2 · AC06 | R01 | Separate input validity checks in `applyCorrection` (CC 45, file health 4.38) from truth matching and mass correction. | Test below, at and above configured absolute eta, mass and transverse momentum maxima, plus zero mass and missing truth matches. Match return codes and jet state, including rejected cases. |
| R07 | P2 · AC09 | R01 | Separate argument handling from systematic iteration in the smearing example (CC 56) and isolate the numerical comparisons in `testResolution` (CC 31 for `test1`). | Existing invocations preserve exit codes, nominal and varied cases, data and simulation values, and absolute versus relative resolution conventions. Keep the original reference outputs independent of the rewritten utilities. |
| R08 | P3 · AC03, AC04 and AC08 | None (inspection only) | Review histogram ownership and validity at the AC03–AC04 boundary. Trace a representative AC08 input through its consumer. | Document producer, consumer, histogram keys, axes, validity and lifetime. Require a demonstrated defect or maintenance problem before proposing a redesign. |

#### Execution and evidence

The baseline [CMake file](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/CMakeLists.txt) defines standalone executables under `XAOD_STANDALONE`. It contains no `atlas_add_test` registrations. Start with `JetUncertainties_testTool`, `JetUncertainties_testBJetRegression`, `JetUncertainties_testResolution`, `FFJetSmearingTool_MyExample` and the plotting programs where applicable. Add assertions for cases they do not cover. The [b-jet test](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/util/testBJetRegression.cxx#L5) covers the local shifts and gate. End-to-end composition with the external regression algorithm requires separate evidence.

For each entry, retain the baseline and candidate revisions, build flags, AnalysisBase and ROOT versions, calibration identifiers and checksums, command line, input events, random state where applicable, raw outputs and comparison result. Compare discrete outputs exactly. For floating-point outputs record absolute and relative tolerances per observable before testing, justified by numerical precision and repeatability. Check unexpected non-finite values explicitly. Freeze random inputs for paired runs where supported. If only distributional comparisons are possible, specify sample size, observables and limits before running them.

Use separate reversible changes. Keep the reference data fixed while checking a candidate. Stop on unexplained numerical differences and revert the affected extraction before proceeding with dependent work. Have a second maintainer reproduce R03 and R05 because of the two offboarding flags. Re-measure complexity across the original and extracted functions using consistent settings. A higher Code Health score cannot establish scientific equivalence.

Source checks include [configuration predicates](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/Root/ConfigHelper.cxx#L218), [correction bounds](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/Root/FFJetSmearingTool.cxx#L659) and [resolution calculations](https://github.com/ventersdorp/JetUncertainties/blob/30dc850/util/testResolution.cxx#L225). This session did not build or run the scientific software.
