# JetUncertainties hotspots and File X-Ray

30 December 2026 · CodeScene Cloud project 88825 · configured branch `main`

## File hotspots

CodeScene flagged these seven files in the [header-inclusive inventory](2026-12-30-header-scope.md) at 00:48:39 UTC. The file hotspot window was one year. The dashboard reported Hotspot Code Health of 3.3 and Average Code Health of 6.9. The source commit was unavailable.

| File | Commits | Lines | Code Health |
|---|---:|---:|---:|
| Root/JetUncertaintiesTool.cxx | 7 | 2327 | 1.82 |
| util/FFJetSmearingTool_MyExample.cxx | 6 | 347 | 7.42 |
| JetUncertainties/JetUncertaintiesTool.h | 4 | 213 | 10.00 |
| util/MakeUncertaintyPlots.cxx | 3 | 1486 | 1.63 |
| Root/FFJetSmearingTool.cxx | 2 | 662 | 4.38 |
| Root/ConfigHelper.cxx | 2 | 251 | 8.96 |
| util/testResolution.cxx | 2 | 241 | 8.54 |

The two unhealthy hotspots account for 3,813 of 5,527 measured lines (69%). JetUncertaintiesTool.cxx had the highest file change count and a decline in Code Health from 1.86 to 1.82.

## Root/JetUncertaintiesTool.cxx

The following rows were visible in the CodeScene X-Ray Hotspots screenshot supplied on 30 December. This is an excerpt. The X-Ray badge displays 1, whereas the [Virtual Code Review](2026-12-30-code-health-review.md) reports 1.82. The reason for the display difference is unverified.

| Displayed entry (class prefix omitted) | Change frequency | Lines | Function complexity |
|---|---:|---:|---:|
| initialize | 11 | 568 | 103 |
| buildUncertaintyComponent | 9 | 301 | 77 |
| JetUncertaintiesTool | 6 | 73 | 2 |
| ATLAS_NOT_THREAD_SAFE (11/11) | 6 | 40 | 6 |
| applyCorrection | 5 | 178 | 52 |
| getUncertaintySet | 4 | 25 | 4 |
| ~JetUncertaintiesTool | 4 | 25 | 3 |

The [Cloud X-Ray guide](https://codescene.io/docs/guides/technical/xray.html) describes a maximum of 200 revisions. The exact interval for this run is unknown. These frequencies cannot be treated as annual counts or summed to infer unique file commits.

The strongest candidates for inspection are `initialize` and `buildUncertaintyComponent`. X-Ray reports 869 lines for these two methods combined, compared with 641 in the [Large Method review](2026-12-30-code-health-review.md#large-method). The line-count conventions are unverified, so the previous estimate of 37.3% of the file is withdrawn. Both have complex conditions, complex and large methods, multiple regions of nested logic and deep nesting. Their high change frequencies reinforce the earlier review. By contrast, the constructor has six changes and complexity 2. Frequency alone does not establish maintenance difficulty. The screenshot does not show the frequency for `addBJetRegressionComponents`. No conclusion about scientific correctness follows from these results.

## Internal Change Coupling

The CodeScene X-Ray view for `Root/JetUncertaintiesTool.cxx` on 30 December 2026 reported “No significant internal temporal coupling found.”

CodeScene flagged no pair of functions in this file as changing together significantly. The individual change counts for `initialize` (11), `buildUncertaintyComponent` (9) and `applyCorrection` (5) do not show how often their changes coincided. The view gives neither joint counts nor the reporting threshold. This result does not establish that functions never changed together, rule out dependencies in the code or address coupling between files.

## Structural Recommendations

On 30 December 2026, the X-Ray Structural Recommendations tab for `Root/JetUncertaintiesTool.cxx` reported no significant structural recommendations. The screen did not explain the decision or specify a threshold.

The Virtual Code Review still flags complex logic within individual functions. For example, `initialize` has cyclomatic complexity 103 and 22 separate regions of nested logic. These observations support examining that function. The X-Ray tab provides no specific proposal for reorganising the file. Its result alone cannot establish whether the file is well structured.

## Change Frequency Distribution

CodeScene X-Ray for `Root/JetUncertaintiesTool.cxx`, 30 December 2026. The horizontal axis orders functions by decreasing change frequency. The vertical axis shows changes per function. The descending curve is a ranking, not a timeline.

| Approximate positions on the zero-based horizontal axis | Changes per function | Estimated function count |
|---|---:|---:|
| 0–9 | 3 to 11 | 10 |
| 10–35 | 2 | 26 |
| 36–59 | 1 | 24 |
| 60 onwards | 0 recorded | about 35 if the chart covers all 95 functions counted by the review |

The graph suggests roughly 60 functions with recorded changes. These estimates come from the supplied chart, not an exported dataset. The leading ten entries appear to have frequencies 11, 9, 6, 6, 5, 4, 4, 3, 3 and 3. They account for approximately 54 of 130 function changes (42%). A single commit can change several functions. These counts cannot establish the share of effort, unique commits or changes in a particular year.

The Hotspots table confirms that `initialize` (11 changes, complexity 103) and `buildUncertaintyComponent` (9 changes, complexity 77) lead the ranking. Both warrant inspection first because their frequent changes coincide with high complexity. The distribution alone cannot establish that they change together or that either contains a defect.
