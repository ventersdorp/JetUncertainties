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

A knowledge island can have several contributors if one contributed at least 95% of the code under the [CodeScene Cloud definition](https://codescene.io/docs/terminology/codescene-terminology.html). This explains how the knowledge island count can exceed the single-author count. The 43% figure measures a share of code. The 131 islands are a count of files. The Knowledge Risks map shows 192 files, matching the coordination total. The dashboard’s 131 knowledge islands therefore represent 68.2% of the files shown.

Authorship concentration warrants checking whether other maintainers can review and modify the affected files. Git attribution alone cannot establish who understands the code or whether losing two contributors would make it unmaintainable. The dashboard reports no knowledge islands in complex hotspots. It does not identify individual files in that category, so the status of `Root/JetUncertaintiesTool.cxx` requires a file-level check.

The 28 possible ex-developers are candidates for verification. Inactivity alone does not establish departure. Until contributor status is verified, the displayed 100% familiarity and zero former-contributor figures cannot establish that all expertise remains available.

## Knowledge Risks map, 31 December 2026

The system view under Team Dynamics → Individuals → Knowledge Risks shows 192 files at a commit threshold of 0. The path search and owner filter are empty. Yellow indicates a knowledge island and white indicates multiple active developers.

Yellow circles predominate in several groups of scripts, including `CommonScripts`, `Final2012` and `Moriond2016`. In `Root`, most of the larger circles are white, with yellow circles concentrated among smaller files. The `util` and `JetUncertainties` groups contain both colours. These are visual observations. The overview does not give exact counts by folder.

The map is consistent with knowledge islands accounting for a greater share of files than of code. It does not establish which scripts are still maintained or identify the authorship category of `Root/JetUncertaintiesTool.cxx` by name.

## File check for Root/JetUncertaintiesTool.cxx, 31 December 2026

The selected file has a white fill in Knowledge Risks, indicating Multiple Active Developers. The commit threshold is 0 and the owner and path filters are empty. The main author’s 53% share falls below the documented 95% knowledge island threshold.

| File metric | Displayed value |
|---|---:|
| Authors | 21 |
| Main author share | 53% |
| Fragmentation | 0.68 |
| Code by former contributors | 0% |
| Commits over one year | 7 |
| Lines of code | 2,327 |

Fragmentation indicates how widely contributors share development work. The value 0.68 is an index. It does not quantify the percentage of knowledge shared. The 21 recorded authors cannot be treated as 21 current maintainers. The project has no configured former contributors, so the 0% figure remains inconclusive.

The [Code Health score of 1.82](2026-12-30-hotspots-xray.md) and [204 cumulative couplings](2026-12-30-change-coupling.md) still warrant technical review. The file does not meet the knowledge island criterion. The summary leaves open how the remaining 47% is distributed among the other 20 authors.

## Authors treemap for Root/JetUncertaintiesTool.cxx, 31 December 2026

Three author entries account for approximately 78% of historical contributions to this file. The second and third entries together account for about 25 percentage points, just over half of the 47% outside the leading entry.

| Author entries in descending order | Share | Evidence |
|---|---:|---|
| First | 53% | File metrics panel |
| Second | ≈14% | Treemap area |
| Third | ≈11% | Treemap area |
| Fourth | ≈5% | Treemap area |
| Fifth | ≈5% | Treemap area |
| Remaining 16 combined | ≈12% | Residual area |

Each estimate uses the rectangle’s area divided by the full chart area (approximately 509 × 509 pixels), rounded to a whole percentage. The first rectangle occupies about 53% of the chart, consistent with the panel. The screenshot supplies no exact numerical breakdown for the other entries.

The distribution shows concentrated historical authorship even though the file falls below the knowledge island threshold. Author entries may include shared identities. The chart cannot establish how many people can maintain the file today. The dashboard’s 72% for two developers covers the project as a whole and cannot be substituted for this file’s distribution.

## Off-boarding simulation, 31 December 2026

The Bus Factor page under Simulations → Offboarding displayed “Analysis Disabled”. CodeScene attributed the restriction to administrator settings. No simulation ran and no numerical bus factor or projected change in code familiarity was available.

The dashboard attributes 72% of the project’s code to two developers. That figure describes historical authorship. It cannot establish how much knowledge would remain if either or both left, or how many departures would make the project unmaintainable.

## Coordination Needs map, 31 December 2026

Team Dynamics → Individuals → Coordination Needs shows 192 files with the commit threshold at 0 and no path or owner filter. The dashboard counts put 22 of 192 files (11.5%) in Medium, the highest category observed. No files fall in High.

Several orange (Medium) circles appear in `Root`, `util` and the `JetUncertainties` header folder. Pale circles (None) predominate in `CommonScripts`, `Final2012` and `Moriond2016`. These same groups showed many knowledge islands. A single author can work on a file without coordinating edits with others, yet leave few other contributors familiar with it.

### Selected file and combined assessment

The selected path and metrics panel identify `Root/JetUncertaintiesTool.cxx`. Its orange fill matches Medium. It is one of 22 files in the highest coordination category observed in this analysis. The commit threshold remains 0 and the map shows 192 files.

| Evidence | Finding |
|---|---|
| [Hotspot and X-Ray](2026-12-30-hotspots-xray.md) | Code Health declined from 1.86 to 1.82. Cyclomatic complexity reached 103 in `initialize` and 77 in `buildUncertaintyComponent`. |
| [Change coupling](2026-12-30-change-coupling.md) | 204 cumulative co-changes, the highest reported count |
| Coordination Needs panel | 2,327 lines, 7 commits in one year, 21 recorded authors, 53% main author share and fragmentation of 0.68 |
| Knowledge Risks | Multiple Active Developers. The displayed 0% by former contributors remains inconclusive because none are configured. |

The file warrants early review because its most complex methods also changed frequently and the file often changed alongside others. Start with `initialize`, then `buildUncertaintyComponent`. For each proposed change, identify who can independently review the scientific behaviour and which related components need regression checks.

Medium coordination needs indicate overlap in contributors’ work. The evidence does not establish coordination failures, a single-person dependency or a project-wide correlation between complexity and coordination.
