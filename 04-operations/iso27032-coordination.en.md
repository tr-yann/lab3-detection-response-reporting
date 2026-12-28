[Lire en Français](iso27032-coordination_fr.md) | English Version

# ISO/IEC 27032 Coordination Runbook

ISO/IEC 27032 provides guidance for cybersecurity coordination and information sharing. It does not create a universal regulator, reporting portal or incident deadline. During an incident, the SOC coordinates with the entity's incident command, competent authorities, law enforcement, suppliers and trusted sector peers as applicable.

## 1. NIS2 coordination
- **Applicability:** Confirm that the affected legal entity and service fall within NIS2 scope and that the incident meets the significant-incident criteria.
- **Recipient:** Identify the CSIRT or competent authority designated under the applicable national implementation. For a French entity, verify the competent route for its sector and status; do not assume that ANSSI/CERT-FR is the recipient in every case.
- **Timing:** Where applicable, assess the early-warning, incident-notification and final-report stages under Article 23 and the national procedures. Record the legal trigger and each deadline separately.
- **Evidence:** Preserve the scope decision, classification rationale, contact route, submissions and acknowledgements.

## 2. DORA coordination
- **Applicability:** Use this route only for a financial entity within DORA's scope and an ICT-related incident meeting the applicable classification and reporting criteria.
- **Recipient:** Confirm the competent financial authority and reporting channel from the entity's authorisation and supervisory arrangements. Do not assume ACPR, AMF or a single generic DORA portal.
- **Timing:** Apply the initial, intermediate and final reporting requirements under DORA and the applicable technical standards, based on the entity's awareness and major-incident classification timestamps.
- **Evidence:** Retain the classification decision, timeline, submitted versions and authority acknowledgements. Outsourcing report preparation does not transfer the financial entity's accountability.

## 3. GDPR coordination
- **Applicability:** Determine whether a personal data breach has occurred and whether it is likely to result in a risk to individuals. Assess communication to affected individuals separately where a high risk is likely.
- **Recipient:** Notify the competent supervisory authority under Article 33 where required. CNIL is the recipient only where it is the competent authority for the processing; assess lead supervisory authority arrangements where relevant.
- **Timing:** Notify without undue delay and, where feasible, within 72 hours after controller awareness. Record reasons for any delay and use phased information where permitted.
- **Evidence:** Preserve the controller-awareness assessment, risk analysis, notification decision and submission record.

## 4. Information sharing
- Share indicators with trusted sector peers or an ISAC only where there is an appropriate legal basis, contractual authority and information-sharing arrangement.
- Apply TLP markings and the recipient restrictions they express. Minimise or pseudonymise personal and customer information; consent is not the only possible legal basis, and sharing must still be lawful and necessary.
- Validate indicators before blocking or distributing them. Record source, confidence, expiry, false-positive review and any restrictions.
- Document external communications and decisions in the incident record.

This runbook is a coordination aid, not legal advice or a substitute for the competent authority's current reporting procedure.
