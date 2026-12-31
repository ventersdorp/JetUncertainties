# Knowledge distribution in JetUncertainties

CodeScene Cloud project 88825, branch `main`. Four dashboard screenshots captured on 31 December 2026 show the analysis dated 30 December 2026 at 00:48 UTC, with 25,526 lines of code and the 1M display selected. The exact source revision and authorship history range are unverified.

## Dashboard baseline

CodeScene rates Knowledge Distribution as Healthy but flags Knowledge Islands for attention. Two developers account for 72% of the code. The dashboard also warns that no former contributors have been configured. This limits any conclusion about knowledge loss.

| Measure | Dashboard result |
|---|---:|
| Code Familiarity | 100% (Good) |
| Code by former contributors | 0% |
| Possible ex-developers | 28 |
| Code with key personnel dependencies | 43% (Attention) |
| Knowledge islands | 131 files |
| Knowledge islands in complex hotspots | 0 files |
| Complex code by former contributors | 0 files |
| Active authors | 6 |
| Median contribution duration | 17 months |
| Longest contribution duration | 110 months |
| Team composition | 33% onboarded, 67% experienced, 0% veterans |

## Coordination needs

| Category | Files |
|---|---:|
| Single author | 104 |
| Low | 66 |
| Medium | 22 |
| High | 0 |
| Total | 192 |

## Interpretation

A knowledge island can have several contributors if one wrote most of the code. This explains how the knowledge island count can exceed the single-author count. The 43% figure measures a share of code. The 131 islands are a count of files. With the same 192-file scope as the coordination panel, they would represent 68.2% of files.

Authorship concentration warrants checking whether other maintainers can review and modify the affected files. Git attribution alone cannot establish who understands the code or whether losing two contributors would make it unmaintainable. The dashboard reports no knowledge islands in complex hotspots. It does not identify individual files in that category, so the status of `Root/JetUncertaintiesTool.cxx` requires a file-level check.

The 28 possible ex-developers are candidates for verification. Inactivity alone does not establish departure. Until contributor status is verified, the displayed 100% familiarity and zero former-contributor figures cannot establish that all expertise remains available.
