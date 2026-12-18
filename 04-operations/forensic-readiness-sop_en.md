[Lire en Français](forensic-readiness-sop_fr.md) | English Version

# Digital Forensics Readiness SOP

## Purpose
This procedure provides a decision framework for preserving digital evidence during incident response. Collection priorities depend on the incident, system type, safety and service-continuity requirements, legal authority, available tooling and the risk of altering evidence. It must be adapted to the organisation's approved forensic procedures.

## 1. Immediate decisions
1. Protect life safety and prevent physical or operational harm. In OT and safety-critical environments, involve the process owner before isolation or shutdown.
2. Activate the incident commander and forensic lead. Confirm authority, scope, legal hold and any privacy or employment-law constraints.
3. Preserve volatile evidence where proportionate and technically safe. Record the time, operator, tool, command, system state and any changes caused by collection.
4. Contain the threat using the least destructive effective method. Network isolation, endpoint containment, suspension of accounts or shutdown each have different operational and evidential consequences.
5. If there is immediate risk to people, safety systems or irreversible damage, follow the emergency safety procedure. Evidence preservation never takes precedence over life safety.

## 2. Evidence volatility
The order of volatility is a guide, not a rigid sequence. The actual order depends on the system and investigative objectives. Potential sources include:
1. CPU registers and cache, where relevant and technically obtainable.
2. RAM and other volatile system state.
3. Active network connections, routing and session state.
4. Running processes, loaded modules and open files.
5. Temporary files, local storage and disk images.
6. Centralised logs, cloud audit records, backups and other retained sources.

Some sources may be lost quickly, while remote logs may be overwritten or retained independently. Coordinate collection priorities with the forensic lead and preserve relevant remote records early.

## 3. Power and isolation decisions
There is no universal rule to keep every compromised machine powered on or to shut it down immediately. Powering off may destroy volatile evidence, while leaving a system running may permit continued exfiltration, encryption, lateral movement or physical disruption.

The incident commander, forensic lead and system owner should document the decision. Consider network isolation, endpoint containment, controlled suspension, live acquisition or shutdown based on threat activity, safety, service impact and evidential value. Do not disconnect or power down OT equipment without the authorised operational and safety decision.

## 4. Evidence collection and integrity
1. Record the system identity, custodian, location, time source, clock offset and observed condition. Capture screen information only where lawful, necessary and safe.
2. Use approved forensic tools and trained personnel for volatile acquisition. Do not copy memory dumps to an ordinary USB device; use encrypted, access-controlled evidence storage.
3. Acquire disk images using an approved write-protected process where feasible. Preserve the original and analyse verified working copies.
4. Calculate and record cryptographic hashes, preferably SHA-256 or an organisation-approved stronger algorithm, at acquisition and after transfer.
5. Maintain a chain-of-custody record covering each collection, transfer, access, copy, analysis and storage event.
6. Preserve relevant cloud, identity, EDR, firewall and central logging records with source metadata and retention context.

## 5. Acceptance and review
The evidence package should include the authorisation, collection plan, tool versions, commands or procedures, timestamps, hashes, custody records, exceptions and known limitations. Record any action that may have altered the system. Obtain legal, privacy and operational review where required.

*This SOP is a training aid. It is not a universal forensic order of operations and does not replace incident-specific safety, legal or evidence-handling procedures.*
