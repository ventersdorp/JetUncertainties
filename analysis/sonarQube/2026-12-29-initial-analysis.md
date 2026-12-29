# Initial SonarQube Cloud analysis

Date: 29 December 2026 (UK local time)

Repository: https://github.com/ventersdorp/JetUncertainties

Branch: `main`

Analysed commit: `a22be0412942546d0ac97de13a60ae361c2220f0`

Analysis method: automatic analysis, enabled and recommended in the project settings.

## Observed results

The project Summary displayed the following values after the initial analysis. Values abbreviated by the interface are approximate.

| Measure | Displayed value | Rating |
|---|---:|---|
| Lines of code | 82k | — |
| Security open issues | 13 | D |
| Reliability open issues | 185 | E |
| Maintainability open issues | 4.6k | A |
| Sonar way quality gate | Not computed | — |

The Summary reported that new code had fewer than 20 lines, so duplication and coverage checks on new code were ignored. The Background tasks page showed two successful processing tasks submitted at 20:39:05 and 20:39:35, finishing at 20:39:12 and 20:39:37 respectively. These times describe report processing, not the full scan duration.

## Scope limitation

These are preliminary observations, not a validated scientific-source-only baseline. The project-level source file exclusion `analysis/**` was saved at approximately 20:48, after both processing tasks completed. A fresh automatic analysis is required to apply and verify the exclusion. The scientific source has not been edited. The new code definition is Previous version.
