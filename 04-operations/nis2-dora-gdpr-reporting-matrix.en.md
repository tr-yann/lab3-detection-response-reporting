[Lire en Français](nis2-dora-gdpr-reporting-matrix_fr.md) | English Version

# NIS2, DORA and GDPR Incident Reporting Matrix

## One incident, separate legal assessments
A single event can trigger more than one legal assessment. Maintain a separate applicability decision, trigger timestamp, deadline calculation, owner and submission record for each regime. A SIEM alert is an investigative signal; it is not automatically the legal awareness timestamp for every regime.

**DORA/NIS2 interaction:** For a financial entity within DORA's scope, DORA is the sector-specific Union act for overlapping ICT risk-management and incident-reporting requirements. Do not create a parallel NIS2 report for the same DORA-covered reporting duty. Assess any distinct residual NIS2 obligation separately. For entities or services outside DORA, apply NIS2 where the entity and incident fall within its scope.

| Regime | Relevant trigger | Reporting route | Time limit | Key evidence |
|---|---|---|---|---|
| NIS2 | The in-scope entity becomes aware of a significant incident | CSIRT or competent authority designated under national implementation | Early warning without undue delay and within 24 hours; incident notification within 72 hours; final report within one month after the incident notification. If the incident is ongoing, provide a progress report and submit the final report within one month after handling. | Awareness rationale, significance assessment, early warning, notification, updates and final report |
| DORA | The financial entity becomes aware of an ICT-related incident; classification as major determines the initial-report deadline as well | Relevant competent financial authority, determined by the entity's authorisation and supervisory arrangements | Initial report as early as possible, within 4 hours after classification as major and no later than 24 hours after awareness; intermediate report within 72 hours after initial notification; final report within one month after the intermediate report or latest update. | Awareness time, classification time and rationale, initial/intermediate/final submissions and acknowledgements |
| GDPR Article 33 | The controller becomes aware that a personal data breach has occurred | Competent data protection supervisory authority | Without undue delay and, where feasible, within 72 hours after controller awareness, unless the breach is unlikely to result in risk to individuals; reasons required if late. | Controller awareness rationale, breach assessment, risk assessment, notification decision and submission evidence |

## Supplier and processor notifications
- Record when the supplier or processor first became aware, when it notified the organisation, and when the organisation received and acknowledged the notice.
- A processor must notify the controller without undue delay after becoming aware of a personal data breach. The controller's Article 33 assessment and clock must be recorded separately.
- A supplier's awareness timestamp does not automatically replace the regulated entity's own awareness assessment under NIS2 or DORA. Assess the facts, contractual terms and applicable law.
- Contractual notification periods are operational escalation requirements. They do not transfer or suspend the regulated entity's statutory responsibility.
- Where DORA reporting is outsourced, the financial entity remains responsible for fulfilling the reporting requirements.

## Minimum incident timeline record
Record each event in UTC with its source and author:
1. First technical alert and source system.
2. First human review and initial triage.
3. Supplier or processor awareness, notification dispatch and receipt.
4. Entity awareness of the ICT or cyber incident, with the facts supporting that assessment.
5. NIS2 significant-incident assessment and decision time, where applicable.
6. DORA major-incident classification time, criteria and decision owner, where applicable.
7. Controller awareness of a personal data breach and the Article 33 risk assessment.
8. Each legal or regulatory decision, escalation, submission and acknowledgement.

Do not backdate timestamps. If a time is uncertain, record the estimate, confidence, source and reason. Preserve the original alert and message metadata.

## Operational controls
- Start deadline calculations from the regime-specific legal trigger, not from a single generic "incident start" field.
- Run applicable assessments in parallel; do not wait for one regulator's classification before assessing another regime.
- Escalate to Legal, Compliance, the DPO, incident command and executive management.
- Maintain separate reports and submission channels where required.
- Record a reasoned decision where a regime is not applicable or notification is not required.
- Reassess decisions when new facts arrive and preserve every version.

## Sources and scope
This training matrix summarises Directive (EU) 2022/2555, Regulation (EU) 2016/679 Article 33, Regulation (EU) 2022/2554 and Commission Delegated Regulation (EU) 2025/301. National implementation, sector-specific rules, competent-authority procedures and entity-specific applicability must be checked before operational use. This document is not legal advice.
