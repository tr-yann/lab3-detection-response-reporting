[Lire en Français](context_fr.md) | English Version

# Context: Detection, Response and Regulatory Reporting

## Business Problem
A regulated financial entity needs to build a Security Operations Centre (SOC) capability. The challenge is to detect and respond to incidents while applying the correct, separate reporting tests under DORA and the GDPR. NIS2 must also be considered where it applies, but DORA is the sector-specific legal act for overlapping ICT risk-management and incident-reporting requirements for financial entities in its scope. The same DORA-covered reporting duty must not be duplicated as a NIS2 report without a separate legal basis.

## Regulatory Constraints
- **DORA (Regulation (EU) 2022/2554), Articles 17–19:** ICT-related incident management, classification and reporting of major ICT-related incidents to the relevant competent authority.
- **Commission Delegated Regulation (EU) 2025/301, Article 5:** Initial notification as early as possible, within four hours after classification as major and no later than 24 hours after the entity becomes aware; intermediate report within 72 hours after the initial notification; final report no later than one month after the intermediate report or latest update.
- **NIS2 (Directive (EU) 2022/2555), Article 23:** The 24-hour early warning, 72-hour incident notification and one-month final report apply where NIS2 incident-reporting obligations are applicable. For financial entities covered by DORA, DORA replaces the overlapping NIS2 risk-management and incident-reporting requirements.
- **GDPR Articles 33–34:** Notify the supervisory authority without undue delay and, where feasible, within 72 hours after becoming aware of a personal data breach where the breach is likely to result in a risk to individuals. Communicate to affected individuals without undue delay where the breach is likely to result in a high risk.

## Success Criteria
1. **Detection:** A functional local SIEM environment ingests logs and triggers alerts mapped to MITRE ATT&CK techniques.
2. **Automation:** Response playbooks support containment, with human approval for destructive or business-impacting actions.
3. **Classification:** A decision matrix keeps DORA, any applicable NIS2 duties and GDPR breach assessment separate.
4. **Reporting:** Templates identify the correct competent authority and reporting clock for the entity's actual regulatory status; authority names and submission channels must be confirmed before operational use.

## Scope
- In scope: Linux endpoint log ingestion, brute-force and impossible-travel detection use cases, controlled response actions, and reporting workflows.
- Out of scope: EDR agent deployment at scale, threat hunting and 24/7 managed SOC operations.

This is a training and portfolio environment, not a legal determination or an operational reporting service.
