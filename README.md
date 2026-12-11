# Lab 3: Detection, Response and Three-Regulatory Incident Reporting

🇬🇧 English Version (Scroll down for 🇫🇷 French Version)

## Business Problem
A regulated financial entity needs a detection and response capability that satisfies three incident reporting regimes simultaneously. NIS2 requires an early warning within 24 hours. DORA requires incident classification and reporting to financial authorities. GDPR requires breach notification within 72 hours. The same incident can trigger all three. The IR process must classify, report, and document correctly.

## Key Features
- **Detection Pipeline:** A local SIEM setup using Wazuh and Docker to detect simulated attacks.
- **Automated Response:** SOAR playbooks to automatically block brute force attacks and isolate endpoints.
- **Regulatory Convergence:** A classification matrix that determines if an incident is significant under NIS2, major under DORA, or a breach under GDPR.
- **Reporting Templates:** Production ready templates for ANSSI (NIS2), ACPR (DORA), and CNIL (GDPR).
- **ISO 27032 Coordination:** Runbooks for cross organizational incident response.

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: Incident classification matrix and regulatory mapping.
- `03-put in placeation/`: Docker compose, Wazuh rules, and response playbooks.
- `04-operations/`: MTTR metrics, dashboards, and ISO 27032 coordination.
- `05-governance/`: NIS2, DORA, and GDPR reporting templates.

---

<details>
<summary><b>🇫🇷 Cliquez ici pour lire la version française</b></summary>

<br>

# Lab 3 : Détection, Réponse et Déclaration d'Incidents Multi-Réglementaire

## Le Problème Métier
Une entité financière réglementée a besoin d'une capacité de détection et de réponse qui satisfait simultanément trois régimes de déclaration d'incidents. NIS2 exige une alerte précoce dans les 24 heures. DORA exige une classification des incidents et une déclaration aux autorités financières. Le RGPD exige une notification de violation dans les 72 heures. Le même incident peut déclencher les trois. Le processus de réponse doit classifier, déclarer et documenter correctement.

## Fonctionnalités Clés
- **Pipeline de Détection :** Une configuration SIEM locale utilisant Wazuh et Docker pour détecter des attaques simulées.
- **Réponse Automatisée :** Des playbooks SOAR pour bloquer automatiquement les attaques par force brute et isoler les terminaux.
- **Convergence Réglementaire :** Une matrice de classification qui détermine si un incident est significatif au sens de NIS2, majeur au sens de DORA, ou une violation au sens du RGPD.
- **Modèles de Déclaration :** Modèles prêts pour la production pour l'ANSSI (NIS2), l'ACPR (DORA) et la CNIL (RGPD).
- **Coordination ISO 27032 :** Runbooks pour la réponse aux incidents inter-organisationnels.

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Matrice de classification des incidents et mapping réglementaire.
- `03-put in placeation/` : Docker compose, règles Wazuh et playbooks de réponse.
- `04-operations/` : Métriques MTTR, tableaux de bord et coordination ISO 27032.
- `05-governance/` : Modèles de déclaration NIS2, DORA et RGPD.

</details>

