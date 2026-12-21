[Lire en Français](siem-soar-soc-edr-xdr-operating-model_fr.md) | English Version

# SIEM, SOAR, SOC, EDR and XDR Operating Model

## 1. SOC operating model
- **Tier 1:** triage, alert validation, false positive filtering, initial ticket creation.
- **Tier 2:** investigation, correlation, containment recommendation, escalation.
- **Tier 3:** advanced detection, threat hunting, malware analysis, detection engineering.
- **SOC Manager:** SLAs, metrics, staffing, escalation governance, reporting.

## 2. RACI

| Activity | SOC T1 | SOC T2 | SOC T3 | SOC Manager | IT Ops | CISO |
|---|---|---|---|---|---|---|
| Alert triage | R | C | I | A | I | I |
| Investigation | C | R | C | A | C | I |
| Containment | I | C | R | A | R | I |
| Detection engineering | I | C | R | A | I | I |
| Major incident escalation | I | C | C | R | C | A |
| Regulatory reporting input | I | I | C | R | I | A |

## 3. SLAs and escalation
- Critical: triage 15 min, escalation 30 min, containment target 1 h.
- High: triage 30 min, escalation 1 h, containment target 4 h.
- Medium: triage 4 h, containment target 24 h.
- Shift handover: open incidents, pending approvals, anomalies, watchlist.

The tier structure, RACI assignments and time targets above are illustrative operating-model examples, not universal staffing requirements or statutory deadlines. Validate them against service hours, alert volumes, business criticality, safety constraints, delegated authority and available responders before adopting them. Define an incident commander and an operational service owner for each response process.

## 4. SIEM architecture
- Collection: endpoint agents, syslog, cloud audit logs, identity logs, network sensors, application logs.
- Normalization: ECS or CEF field model, asset and identity enrichment.
- Storage: hot, warm and cold tiers with retention aligned to NIS2, DORA and legal requirements.
- Detection: correlation rules, threshold rules, anomaly rules, threat intelligence matching.
- Output: alerts, cases, dashboards, audit trail.

## 5. SOAR architecture
- Playbook orchestration and case management.
- Enrichment: threat intelligence, asset criticality, identity context, reputation.
- Actions: block IP, disable user, isolate host, quarantine file, open ticket, notify.
- Guardrails: destructive or business-impacting actions require human approval.
- Versioning, testing and rollback for playbooks.

## 6. EDR telemetry and containment
- Telemetry: process creation, command line, file, registry, network, memory, user context.
- Containment: network isolation, process termination, file quarantine, live response.
- Evidence: preserve volatile data before reboot; record action timestamps.
- Limitations: cannot cover OT PLCs or unmanaged legacy devices.

## 7. XDR correlation
- Correlate endpoint, identity, email, network, cloud and SaaS telemetry.
- Map detections to MITRE ATT&CK techniques.
- Use cross-domain context to reduce false positives and raise confidence.

## 8. Key metrics
- MTTD, MTTR, alert backlog, false positive rate, automation rate, detection coverage by ATT&CK technique.

