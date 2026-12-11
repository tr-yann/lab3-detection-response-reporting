[🇫🇷 Lire en Français](incident-classification-matrix_fr.md) | 🇬🇧 English Version

# Incident Classification Matrix

## 1. The Convergence Challenge
When an incident occurs, the SOC must evaluate it against three distinct regulatory lenses. An incident is rarely just one type. A data breach often involves a service disruption. 

## 2. Classification Criteria

| Criterion | NIS2 Significant Incident | DORA Major Incident | GDPR Personal Data Breach |
| :--- | :--- | :--- | :--- |
| **Service Disruption** | Severe operational disruption | Critical function affected | Not applicable |
| **Financial Impact** | Significant | Material | Not applicable |
| **Data Impact** | Not applicable | Not applicable | Personal data compromised |
| **Affected Parties** | Other entities or sectors | Clients, counterparties | Data subjects |

## 3. The Reporting Timeline

1. **Hour 0**: Detection and initial triage.
2. **Hour 24**: Deadline for NIS2 Early Warning to ANSSI.
3. **Hour 72**: Deadline for NIS2 Incident Notification, DORA Report to ACPR, and GDPR Breach Notification to CNIL.
4. **Month 1**: Deadline for NIS2 Final Report.

## 4. Decision Flow
1. Detect incident.
2. Assess data impact. If personal data is compromised, the GDPR 72 hour clock starts. Notify CNIL.
3. Assess operational impact. If significant under NIS2, the 24 hour clock starts. Notify ANSSI.
4. Assess financial impact. If major under DORA, report to ACPR.
5. A single incident can trigger all three. File separate reports for each authority.

