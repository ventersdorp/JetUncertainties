# 1. JetUncertainties codebase analysis

Baseline commit `bf6ab05`. Line counts are from `cloc` 2.12 and exclude blank lines and comments. Complexity is from `lizard`. Dependencies come from the `#include` lines.

## Main findings

1. **The production library is small: 9,837 lines of C++ in 62 files.** The other 20,000 or so lines are test programs, plotting macros and old scripts. Sonargraph should look at the library only.
2. **One class dominates.** `JetUncertaintiesTool.cxx` has 2,327 lines, about 29% of the library's `.cxx` code, and directly uses 27 of the 30 other library components.
3. **There is one real dependency cycle:** `JetUncertaintiesTool` ↔ `CorrelationMatrix`.
4. **It cannot be built alone.** It needs the ATLAS software framework. This is the main obstacle for Sonargraph, and the setup guide deals with it.

## Purpose

The Large Hadron Collider's ATLAS experiment measures *jets*: sprays of particles produced in collisions. Every measured jet energy, mass and shape has an uncertainty. This package answers the question *"how wrong could this jet measurement be, and why?"*

It provides two tools that physicists call from their own analysis programs:

| Tool | Job |
|---|---|
| `JetUncertaintiesTool` | Reads a configuration file, builds a list of independent uncertainty sources, and shifts a jet's energy, mass or related quantities by each one |
| `CP::FFJetSmearingTool` | Adjusts (smears) simulated jet mass so that it better covers differences from real data |

Example: a configuration file in `share/JES_2016` lists `JESComponent.1.Name: EffectiveNP_1`, `JESComponent.2.Name: EffectiveNP_2`, and so on. The tool turns each entry into one uncertainty object in memory.

The code was imported from ATLAS Athena (`Reconstruction/Jet/JetUncertainties`), licence Apache-2.0.

## Size and languages

The repository has **409 files** and about 5 MB of content.

| Language | Files | Code lines | Role |
|---|---:|---:|---|
| C++ (`.cxx`, `.C`, `.cpp`) | 52 | 13,626 | Library, test programs, plotting macros |
| Python | 106 | 9,673 | Old input-preparation scripts |
| Shell | 22 | 4,423 | Old batch scripts |
| C++ headers (`.h`) | 34 | 2,205 | Declarations |
| CMake, XML, text, Markdown | 4 | 105 | Build and notes |
| **Total** | **218** | **30,032** | |

The remaining 191 files are 182 `.config` files, 7 `.root` data files and 2 README files. Of the Python files, 16 are exact copies of others. About 100 use Python 2 `print` statements, so they will not run under Python 3.

### Where the code lives

| Folder | Files | Code lines | Contents | Analyse in Sonargraph? |
|---|---:|---:|---|---|
| `JetUncertainties/` | 32 | 1,673 | 31 public headers, 1 XML file | **Yes** |
| `Root/` | 30 | 8,159 | Library source | **Yes** |
| `src/components/` | 1 | 5 | Registers the two tools with the framework | **Yes** |
| `util/` | 8 | 3,695 | Seven command-line programs and a helper header | Skip at first |
| `testingMacros/` | 152 | about 16,400 | Plotting macros and scripts, mostly 2012–2018 | **No** |
| `share/` | 184 | not code | Configuration and calibration data | **No** |

## Structure

Compare it with a workshop: the tool reads an order (configuration), makes parts (components), groups them, and applies them to a jet.

| Layer, top to bottom | Classes | Role |
|---|---|---|
| Entry points | `JetUncertainties_entries` | Registers tools |
| Tools | `JetUncertaintiesTool`, `FFJetSmearingTool` | What users call |
| Correlation | `CorrelationMatrix` | Builds correlation plots |
| Grouping | `UncertaintySet`, `UncertaintyGroup` | Collects components |
| Components | `UncertaintyComponent` and 17 subclasses | One class per kind of uncertainty |
| Histograms | `UncertaintyHistogram`, `ValidityHistogram`, `ResolutionHelper` | Look up values |
| Foundation | `Helpers`, `JetHelpers`, `ConfigHelper`, `UncertaintyEnum` | Shared utilities |

This layering is inferred from the code. It is not documented by the original authors.

Two design patterns explain most of it:

- **Inheritance:** 17 classes such as `PtUncertaintyComponent` extend `UncertaintyComponent`. The parent handles checks; each child supplies its own calculation.
- **Factory:** `JetUncertaintiesTool::buildUncertaintyComponent` reads a configuration entry and decides which of the 17 to create.

### Internal dependencies

Treating each header and source pair as one component, the main build has 31 components and 90 direct dependencies.

| Most used by others | Used by | Uses the most others | Uses |
|---|---:|---|---:|
| `Helpers` | 27 | `JetUncertaintiesTool` | 27 |
| `UncertaintyComponent` | 19 | `UncertaintyComponent` | 4 |
| `UncertaintyEnum` | 8 | `UncertaintyGroup` | 4 |

Average component dependency (ACD) is 8.2 and normalised cumulative component dependency (NCCD) is 1.96. An NCCD above 1 means the code is more interconnected than a balanced tree of the same size.

### Two structural problems

**Cycle: `JetUncertaintiesTool` ↔ `CorrelationMatrix`.** The tool creates a `CorrelationMatrix` (`Root/JetUncertaintiesTool.cxx`, lines 2159 and 2178). `CorrelationMatrix` then takes the tool as a parameter in six of its functions. Neither can be understood, tested or reused without the other.

**Upward dependency: `CombinedMassUncertaintyComponent` → `UncertaintyGroup`.** A single component contains whole groups of components. It breaks the layering but does not form a cycle. It may be deliberate, since combined mass is made from two sub-measurements.

## Complexity

Cyclomatic complexity counts the separate paths through a function. Above 15 is Sonargraph's default warning level for its modified version of the metric.

| Library function | Complexity | Lines |
|---|---:|---:|
| `JetUncertaintiesTool::initialize` | 99 | 390 |
| `JetUncertaintiesTool::buildUncertaintyComponent` | 76 | 251 |
| `FlavourUncertaintyComponent::initialize` | 55 | 147 |
| `JetHelpers::Interpolate2D` | 51 | 158 |
| `JetUncertaintiesTool::applyCorrection` | 51 | 153 |
| `FFJetSmearingTool::applyCorrection` | 45 | 173 |

Of 519 library functions, 25 exceed 15.

Exact duplication is low, at about 0.5%. However, several component classes are near copies. `PtMassEtaUncertaintyComponent.cxx` and `PtAbsMassEtaUncertaintyComponent.cxx` differ almost only in the class name and one formula.

## Dependencies outside the package

| Group | Examples | Used for |
|---|---|---|
| ROOT (CERN data analysis library) | `TFile`, `TH1`, `TString`, `TEnv` | Files, histograms, text, configuration |
| ATLAS framework | `AsgTools`, `AsgMessaging`, `CxxUtils`, `PathResolver` | Tool base classes, messages, finding files |
| ATLAS event data | `xAODJet`, `xAODEventInfo`, `xAODTracking`, `xAODCore` | The jets themselves |
| ATLAS interfaces | `JetCPInterfaces`, `PATInterfaces`, `ParticleJetTools` | Contracts the tools must satisfy |
| Indirect | Boost, Eigen | Needed by the ATLAS headers |

## Build

`CMakeLists.txt` uses ATLAS-specific commands such as `atlas_add_library`, so plain `cmake` fails. The build defines:

- one library, `JetUncertaintiesLib`
- one framework component and one ROOT dictionary
- one program always, and six more when `XAOD_STANDALONE` is set

A containerised build on 24 December 2026 succeeded with AnalysisBase 25.2.122, GCC 15.2 and C++23. It compiled 39 files: 30 library, 1 component, 1 generated dictionary and 7 programs.

There is no automated test suite in the package on `main`. The `util/test*.cxx` programs are run by hand.

## Limits of this analysis

- Dependencies come from `#include` lines. Sonargraph reads actual code use, so its numbers will differ somewhat.
- "Lines" for functions excludes blanks and comments.
- The numbers describe structure, not whether the physics is correct.
