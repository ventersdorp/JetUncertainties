# JetUncertainties: SonarQube Cloud baseline analysis

**Date:** 29 December 2026 (UTC)  
**Repository:** ventersdorp/JetUncertainties  
**Branch:** main  
**Analysed revision:** b7b59db589e2d1a807b5afa800754ecdd685d941  
**Scientific source reference:** a22be0412942546d0ac97de13a60ae361c2220f0  
**Project key:** ventersdorp_JetUncertainties  
**Analysis UUID (scanner context):** c87946c2-e5e0-4f04-9319-814d97368b8e

## Scope and method

The public GitHub repository was imported into SonarQube Cloud and analysed automatically. The initial scan covered approximately 82,000 non-commenting lines of code. The project-level source exclusion `analysis/**` was then saved, to avoid recursively analysing output from SonarQube, Sonargraph, DV8 and other research tools. A documentation-only commit (b7b59db) triggered the scoped scan, whose successful background task completed at 20:51:38 UTC. The code tree showed six directories and no analysis directory. The difference in scope is not evidence of source remediation.

Configuration: automatic analysis; previous-version new-code definition; Sonar way comprehensive built-in organisational quality profile; Sonar way built-in quality gate. The scanner reported `sonar.sources=.`, UTF-8 encoding, Git SCM, scanner CLI 7.2.0.5079 and automatic C-family analysis. Automatic scanner source exclusions additionally covered Java, VB, C#, Objective-C and Dart suffixes; coverage was excluded for all files. The organisational profile applies to 52 configured languages, not 52 detected project languages. The profile/gate association was restricted by the free plan.

## Results

| Metric | Value |
|---|---:|
| Non-commenting lines of code | 29,932 |
| Total lines | 99,733 |
| Files | 397 |
| Cyclomatic complexity | 5,822 |
| Cognitive complexity | 8,796 |
| Security | 13 open impacts; D |
| Reliability | 136 open impacts; E |
| Maintainability | 4,468 open impacts; A |
| Estimated technical debt | 25,081 minutes (418.02 hours, 52.25 eight-hour days) |
| Technical debt ratio | 2.8% |
| Duplicated lines | 7,930 (8.0% of total lines, rounded) |
| Duplicated blocks | 246 |
| Files containing duplication | 91 |
| Security hotspots | 0 reported in UI |
| Accepted issues | 0 reported in UI |
| Test coverage | Not available |
| Quality gate | Passed |

The quality gate concerns new code (0 new lines and 0 new issues at the scoped scan); it does not imply that the existing code has no defects. Conditions shown were new-code reliability A, security A, maintainability A, security hotspots reviewed 100%, coverage at least 80% and duplication at most 3%. The project ignores coverage and duplication conditions below 20 new lines; automatic analysis also lacks coverage. The previous-version baseline was 2026-12-29 20:38:16 UTC.

### Distribution across directories

| Directory | LOC | Security | Reliability | Maintainability | Debt (min) | Duplicated lines |
|---|---:|---:|---:|---:|---:|---:|
| JetUncertainties | 1,673 | 0 | 0 | 114 | 911 | 0 |
| Root | 8,159 | 0 | 0 | 285 | 2,763 | 239 |
| share | unavailable | 0 | 0 | 0 | 0 | 0 |
| src/components | 5 | 0 | 0 | 0 | 0 | 0 |
| testingMacros | 16,400 | 13 | 136 | 3,699 | 17,588 | 7,450 |
| util | 3,695 | 0 | 0 | 370 | 3,819 | 241 |

The testingMacros directory contains 54.8% of NCLOC, 70.1% of estimated debt, 82.8% of maintainability impacts, 93.9% of duplicated lines and all reported security and reliability impacts. Its duplication density is 31.6%, compared with 2.1% for Root and 4.8% for util. This supports prioritising that directory for investigation, not removing it merely to improve scores.

### Issue inventory

149 distinct open records across ten rules were retrieved for security and reliability. All are within testingMacros. There is no overlap between the two selected qualities in these records.

| Impact | Blocker | High | Medium | Total |
|---|---:|---:|---:|---:|
| Security | 1 | 12 | 0 | 13 |
| Reliability | 8 | 119 | 9 | 136 |

Examples of classes of findings are command handling, file path handling, bounded formatting, Python compatibility and shell-script reliability. These are static-analysis findings requiring review in the actual execution context. The agentic-workflow rule reported a hypothetical LLM/HTTP input path; such an entry point was not established by this exercise. No issues were fixed, accepted, or marked false positive.

### File-level debt concentration

| File | Estimated minutes |
|---|---:|
| testingMacros/run/runMakeUncertaintyPlots.sh | 1,851 |
| util/MakeUncertaintyPlots.cxx | 1,792 |
| testingMacros/python_scripts/CorrelationMatrixHelpers.py | 1,186 |
| Root/JetUncertaintiesTool.cxx | 1,120 |
| util/OptionHelper.h | 660 |

Together these account for approximately 26.4% of estimated debt. Language classifications: XML 183 files, Python 106, C 47, C++ 39, shell 22. These are tool classifications and may not match language assignments from other analysers.

## Threats to validity and interpretation

- The scanner warned that C/C++ automatic analysis was inadvisable for this project. No compilation database or validated ATLAS/ROOT build context was supplied. AutoConfig target, macros and include-path settings were left at defaults rather than guessed. Zero reported security/reliability impacts in the core directories cannot establish an absence of defects.
- Python compatibility was assumed by the scanner to span versions 3.10–3.15. Legacy Python syntax is visible; the appropriate runtime version remains to be established. Some reports may be conditional on version compatibility.
- No coverage value was returned; this is missing evidence, not 0% coverage. The 397 files include configuration files, and 183 have no NCLOC measurement. Code-size, complexity and duplication metrics have different denominators and language support.
- The debt ratio compares estimated remediation cost with estimated development cost, rather than observed person-hours or financial cost. Maintainability A is compatible with many findings. Do not sum percentages or ratings across files.
- No full maintainability issue inventory was exported. Aggregate file-level counts and effort are preserved. The issue CSV includes the 149 selected records and omits unnecessary author, flow and internal metadata.
- These measurements describe static code-level indicators; they do not independently establish architectural debt, dependency cycles, cohesion, runtime quality or scientific correctness. Correlate repository-relative file paths and scope with DV8/Sonargraph, and validate findings with build, test and domain evidence.

## Evidence and validation

The project and directory API responses were inspected in screenshots; project CSV values are transcribed. Directory additive measures were computed from the complete file export and reconciled with the screenshot; directory ratios and densities are taken from the screenshot. The uploaded raw file-metrics JSON contains 397 unique FIL paths and reconciles with all additive project totals. The security/reliability issue export contains 149 unique open issue keys and reconciles with both quality counts. Missing values are preserved in CSV, rather than converted to zero. See README for exact retrieval requests and dataset provenance.

This report supersedes the preliminary interpretation for the scoped scan while retaining the original preliminary report as historical evidence. Publishing these excluded analysis artefacts may produce another automatic scan, but the reported baseline remains the analysis at b7b59db.
