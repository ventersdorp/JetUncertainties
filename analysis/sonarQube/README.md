# SonarQube Cloud analysis evidence

This directory contains the scoped baseline for JetUncertainties, observed on 29 December 2026. The report is anchored to main revision b7b59db589e2d1a807b5afa800754ecdd685d941. It does not claim to describe future analyses or a fully validated C++ build-context scan.

## Artefacts

- `2026-12-29-initial-analysis.md`: retained preliminary report, preceding the scoped analysis.
- `2026-12-29-analysis-report.md`: results, evidence, scope and limitations.
- `project-metrics.csv`: project API screenshot transcription; blank coverage means unavailable.
- `directory-metrics.csv`: additive metrics aggregated from the raw file data and checked against the directory API screenshot; debt ratios and duplication density transcribed from the directory API. Missing measurements for share are blank.
- `file-metrics.csv`: one row per repository-relative path, 397 files; blanks denote omitted values.
- `sonarqube-file-metrics.json`: byte-for-byte uploaded API response (500 requested, 397 returned).
- `issue-summary.csv`: 149 selected open issue records; identifier, path, line, rule, impacted quality, severity, status and estimated effort. Author, flows, comments, hashes and unrelated internal metadata are deliberately omitted. The complete maintainability issue inventory is not included.

The original raw issue response was retained in the user's private uploaded files, not published. No user credentials or internal scanner paths are included.

## Reproducibility

Project: `ventersdorp_JetUncertainties`, branch `main`, automatic analysis, previous version new-code period. Preserve `analysis/**` as the project-level source exclusion. Requests below are read-only; they return current branch measures, not a historical snapshot pinned to the revision. Verify the analysed revision and scope before re-running. No token is included.

Base URL: https://sonarcloud.io

- Project: `/api/measures/component?component=ventersdorp_JetUncertainties&branch=main&metricKeys=ncloc,lines,files,complexity,cognitive_complexity,software_quality_security_issues,software_quality_reliability_issues,software_quality_maintainability_issues,security_rating,reliability_rating,sqale_rating,sqale_index,sqale_debt_ratio,duplicated_lines,duplicated_lines_density,duplicated_blocks,duplicated_files,coverage,alert_status&additionalFields=metrics,periods`
- Directories: `/api/measures/component_tree?component=ventersdorp_JetUncertainties&branch=main&strategy=children&metricKeys=ncloc,lines,files,complexity,cognitive_complexity,software_quality_security_issues,software_quality_reliability_issues,software_quality_maintainability_issues,sqale_index,sqale_debt_ratio,duplicated_lines,duplicated_lines_density,duplicated_blocks,duplicated_files&ps=100`
- Files: `/api/measures/component_tree?component=ventersdorp_JetUncertainties&branch=main&strategy=leaves&metricKeys=ncloc,lines,complexity,cognitive_complexity,software_quality_security_issues,software_quality_reliability_issues,software_quality_maintainability_issues,sqale_index,sqale_debt_ratio,duplicated_lines,duplicated_lines_density,duplicated_blocks&ps=500`
- Issues: `/api/issues/search?componentKeys=ventersdorp_JetUncertainties&branch=main&impactSoftwareQualities=SECURITY,RELIABILITY&issueStatuses=OPEN,CONFIRMED&additionalFields=rules,languages&ps=500`

Check paging totals and collect additional pages if necessary. Keep exact tool identifiers, file paths and language classifications. Technical debt (`sqale_index`) is in minutes; percentages are not additive; ratings use 1=A through 5=E. The coverage measure was absent.

SHA-256 of the original uploaded file-metrics JSON: `f3a8cdac80fd48f3ff6305428cd3d50a009e7b4f44db3a17eca30a94dbcbe97f`.

Documentation: [SonarQube Cloud Web API](https://sonarcloud.io/web_api), [project summary](https://sonarcloud.io/summary/new_code?id=ventersdorp_JetUncertainties).
