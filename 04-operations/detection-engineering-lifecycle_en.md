[🇫🇷 Lire en Français](detection-engineering-lifecycle_fr.md) | 🇬🇧 English Version

# Detection Engineering Lifecycle

## Lifecycle
1. Intake: threat intel, incident lessons learned, audit findings, new business risk.
2. Data readiness: verify log source, fields, latency and coverage.
3. Rule development: correlation, threshold, anomaly, threat intel match.
4. Testing: lab replay, synthetic events, known attack samples.
5. Deployment: versioned rule, peer review, change record.
6. Tuning: false positive analysis, exclusion rules, risk acceptance.
7. Coverage mapping: MITRE ATT&CK technique and data source coverage.
8. Retirement: remove obsolete rules and document reason.

## Required documentation per use case
- Objective and threat scenario.
- Data sources and required fields.
- Logic and thresholds.
- Expected alert and severity.
- False positive handling.
- Test evidence.
- Owner and review date.

## Metrics
- Detection coverage by ATT&CK technique.
- Alert-to-incident ratio.
- False positive rate.
- Mean time to detect.
- Rule age and review status.
