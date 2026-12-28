# Lab 3: Detection, Response and Three Regulatory Incident Reporting

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A regulated financial entity needs a detection and response capability that satisfies three incident reporting regimes simultaneously. A single event may fall under several regimes, but each has its own scope, trigger, classification and timetable. For significant incidents, NIS2 includes an early warning within 24 hours and a subsequent notification; DORA applies its own major-ICT-incident classification and reporting framework; GDPR Article 33 requires notification to the supervisory authority within 72 hours where feasible when the breach is likely to result in a risk to individuals. Applicability and deadlines must be assessed separately for each entity and event.

## Key Features
- **Detection Pipeline:** A local Wazuh 5.0.0 SIEM stack, pinned to the official single-node Docker deployment, with local-only service ports and generated component credentials. Setup and runtime limitations are documented in [English](03-implementation/DEPLOYMENT.en.md) | [Français](03-implementation/DEPLOYMENT.fr.md).
- **SOAR Response Design:** A reference playbook describing brute-force triage, containment and notification actions. Execution requires platform-specific adapters, authorization controls and validation; the repository does not claim a live firewall, Slack or Jira integration.
- **Regulatory Convergence:** A classification matrix that determines if an incident is significant under NIS2, major under DORA, or a breach under GDPR.
- **Reporting Templates:** Training templates for regulatory reporting. They require legal, compliance and supervisory-authority validation before any real submission; they are not official forms.
- **ISO 27032 Coordination:** Runbooks for cross organizational incident response.
- **Digital Forensics:** A forensic readiness SOP defining the Order of Volatility and evidence preservation.

## Run the local Wazuh 5.0.0 lab

The deployment is local-only and uses generated certificates and unique component credentials. Follow [English](03-implementation/DEPLOYMENT.en.md) | [Français](03-implementation/DEPLOYMENT.fr.md), then run:

```bash
cd 03-implementation
bash setup_wazuh.sh
docker compose --env-file .env up -d
docker compose --env-file .env ps
```

The CI pipeline validates Compose configuration and setup-script syntax; it does not start the full Wazuh stack. Complete the runtime checks in the deployment guide before treating the environment as operational.

## SOAR playbook execution boundary / Limites d'exécution des playbooks SOAR

- [SOAR playbook execution boundary (EN/FR)](docs/SOAR_PLAYBOOK_EXECUTION_BOUNDARY.en-fr.md)

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: Incident classification matrix and regulatory mapping.
- `03-implementation/`: Docker compose, Wazuh rules, and response playbooks.
- `04-operations/`: MTTR metrics, dashboards, and ISO 27032 coordination.
- `05-governance/`: NIS2, DORA, and GDPR reporting templates.

## Major-incident governance and evidence retention / Gouvernance des incidents majeurs et conservation des preuves

- [Major-incident governance, decision log and evidence-retention playbook (EN/FR)](04-operations/major-incident-governance-evidence-retention.en-fr.md)

## Supplier incidents and regulatory clock evidence

The supplier notification workflow and incident timeline record are available in English and French:

- [Supplier incident notification workflow (EN)](04-operations/supplier-incident-notification.en.md)
- [Processus de notification des incidents fournisseurs (FR)](04-operations/supplier-incident-notification.fr.md)
- [Incident timeline and regulatory clock record (EN)](04-operations/incident-timeline-record.en.md)
- [Registre chronologique des incidents (FR)](04-operations/incident-timeline-record.fr.md)
- [NIS2, DORA and GDPR reporting matrix (EN)](04-operations/nis2-dora-gdpr-reporting-matrix.en.md)
- [Matrice de déclaration NIS2, DORA et RGPD (FR)](04-operations/nis2-dora-gdpr-reporting-matrix.fr.md)


## Phishing threat detection / Détection des menaces d'hameçonnage

- [Phishing-tool threat modelling and defensive validation (EN/FR)](docs/PHISHING_TOOL_DEFENSIVE_VALIDATION.en-fr.md)

## Additional language resource / Ressource linguistique complémentaire

- [Wazuh deployment guide (EN)]([English](03-implementation/DEPLOYMENT.en.md) | [Français](03-implementation/DEPLOYMENT.fr.md))
- [Guide de déploiement Wazuh (FR)](03-implementation/DEPLOYMENT.fr.md)


---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 3 : Détection, Réponse et Déclaration d'Incidents Multi Réglementaire

## Le Problème Métier
Une entité financière réglementée a besoin d'une capacité de détection et de réponse qui satisfait simultanément trois régimes de déclaration d'incidents. Un même événement peut relever de plusieurs régimes, mais chacun possède son propre champ d'application, son déclencheur, sa classification et ses délais. Pour les incidents significatifs, NIS2 prévoit notamment une alerte précoce dans les 24 heures puis une notification ultérieure ; DORA applique son propre cadre de classification et de déclaration des incidents TIC majeurs ; l'article 33 du RGPD prévoit une notification à l'autorité de contrôle dans les 72 heures lorsque cela est possible, si la violation est susceptible d'engendrer un risque pour les personnes. L'applicabilité et les délais doivent être évalués séparément pour chaque entité et événement.

## Fonctionnalités Clés
- **Pipeline de Détection :** Une configuration SIEM locale utilisant Wazuh et Docker pour détecter des attaques simulées.
- **Conception de la réponse SOAR :** Un playbook de référence décrivant le triage, le confinement et les notifications liés aux attaques par force brute. Son exécution exige des adaptateurs propres à la plateforme, des contrôles d'autorisation et une validation ; le dépôt ne prétend pas disposer d'intégrations actives avec un pare-feu, Slack ou Jira.
- **Convergence Réglementaire :** Une matrice de classification qui détermine si un incident est significatif au sens de NIS2, majeur au sens de DORA, ou une violation au sens du RGPD.
- **Modèles de Déclaration :** Modèles pédagogiques de déclaration. Ils doivent être validés par les équipes Juridique et Conformité ainsi que par l'autorité compétente avant toute transmission réelle ; il ne s'agit pas de formulaires officiels.
- **Coordination ISO 27032 :** Runbooks pour la réponse aux incidents inter-organisationnels.
- **Forensique Numérique :** Une SOP de préparation forensique définissant l'Ordre de Volatilité et la préservation des preuves.

## Exécuter le lab Wazuh 5.0.0 local

Le déploiement est limité à la machine locale et utilise des certificats générés ainsi que des identifiants uniques pour chaque composant. Suivre 03-implementation/DEPLOYMENT.fr.md, puis exécuter :

```bash
cd 03-implementation
bash setup_wazuh.sh
docker compose --env-file .env up -d
docker compose --env-file .env ps
```

Le pipeline CI valide la configuration Compose et la syntaxe des scripts de préparation ; il ne démarre pas la pile Wazuh complète. Effectuer les contrôles d'exécution du guide avant de considérer l'environnement comme opérationnel.

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Matrice de classification des incidents et mapping réglementaire.
- `03-implementation/` : Docker compose, règles Wazuh et playbooks de réponse.
- `04-operations/` : Métriques MTTR, tableaux de bord et coordination ISO 27032.
- `05-governance/` : Modèles de déclaration NIS2, DORA et RGPD.

</details>



*Note : Inclut une SOP de préparation forensique dans `04-operations/`.*





**Additional artifacts:** SIEM/SOAR/SOC/EDR/XDR operating model under 02-architecture and detection engineering lifecycle under 04-operations.
**Artefacts additionnels :** modèle opérationnel SIEM/SOAR/SOC/EDR/XDR dans 02-architecture et cycle de vie de l'ingénierie de détection dans 04-operations.

## Detection rule assurance and response safety / Assurance des règles et sécurité de la réponse

- [Detection rule and response assurance (EN/FR)](04-operations/detection-rule-and-response-assurance.en-fr.md)
- [Static Wazuh rule validator](03-implementation/detection_rule_assurance.py)
- [Automated rule assurance tests](tests/test_detection_rule_assurance.py)
- The illustrative brute-force playbook requires public-IP validation, allowlist checks, successful reputation lookup, analyst approval, time-limited containment and automatic rollback.

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE.en-fr.md)

## Governance and leadership resources

- [Incident governance (EN)](05-governance/incident-governance.en.md)
- [Incident governance (FR)](05-governance/incident-governance.fr.md)


## Scenario status / Statut du scénario

This is a fictional training scenario. The organisation, incidents, telemetry, indicators and reporting examples are synthetic unless a specific source is cited. No production SOC deployment, regulatory filing or measured incident outcome is claimed.

Il s’agit d’un scénario pédagogique fictif. L’organisation, les incidents, la télémétrie, les indicateurs et les exemples de déclaration sont synthétiques, sauf source expressément citée. Aucun déploiement SOC en production, aucune déclaration réglementaire réelle ni aucun résultat d’incident mesuré ne sont revendiqués.
