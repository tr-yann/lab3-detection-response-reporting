[🇫🇷 Lire en Français](context_fr.md) | 🇬🇧 English Version

# Context: Detection, Response and Three-Regulatory Reporting

## Business Problem
A regulated financial entity needs to build a Security Operations Center (SOC) capability. The primary challenge is not just detecting attacks, but navigating the overlapping incident reporting requirements of three distinct European regulations. A single ransomware attack might require an early warning to the national cybersecurity agency, a detailed report to the financial regulator, and a breach notification to the data protection authority.

## Regulatory Constraints
- **NIS2 Article 23**: Requires an early warning within 24 hours of becoming aware of a significant incident.
- **DORA Article 17 to 19**: Requires classification of ICT related incidents and reporting to competent financial authorities.
- **GDPR Article 33 and 34**: Requires notification of a personal data breach to the supervisory authority within 72 hours.

## Success Criteria
1. **Detection**: A functional local SIEM environment that ingests logs and triggers alerts based on MITRE ATT&CK techniques.
2. **Automation**: Automated response playbooks that contain the threat without human intervention for common attacks.
3. **Classification**: A clear matrix that helps the SOC team decide which regulators must be notified and when.
4. **Reporting**: Ready to use templates that satisfy the specific legal requirements of ANSSI, ACPR, and CNIL.

## Scope
- In scope: Log ingestion from Linux endpoints, detection of brute force and impossible travel, automated blocking, and regulatory reporting workflows.
- Out of scope: Endpoint detection and response (EDR) agent deployment at scale, threat hunting, and 24/7 managed SOC operations.

