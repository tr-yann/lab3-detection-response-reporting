# Major-Incident Governance, Decision Log and Evidence Retention | EN / FR

## English

### Purpose and operating principle
This playbook connects technical response, incident command, regulatory assessment and defensible evidence management. Use one canonical incident identifier across the case record, event timeline, classification decisions, action log, evidence register and regulatory communications. Keep the original source records; corrections are additive and attributable.

This is a training artefact. Adapt it to the entity's approved incident-response policy, applicable law, contracts, regulator procedures and records-retention schedule before operational use.

### 1. Canonical incident record
Create the incident record as soon as the event is accepted for investigation. Assign a unique, non-reusable Incident ID (for example, IR-YYYY-NNNN). Record:
- Incident ID; related parent/child incident IDs where events are split or consolidated.
- Affected legal entity, business service, system, geography and business owner.
- Incident commander, record owner, technical lead, Legal/Compliance contact, DPO where relevant, and communications lead.
- Severity, current status, creation time and last update time (UTC).
- Links to the event timeline, decision log, action log, evidence register, supplier records and each regulatory submission.

Do not place sensitive personal data, credentials, tokens or unnecessary forensic content in the general incident summary. Store restricted evidence in the approved evidence repository and reference it by evidence ID.

### 2. Classification and decision log
Record every initial classification, reassessment, escalation and closure decision as a separate, append-only entry. Each entry must include:
- Decision ID and Incident ID.
- Decision type and regime (internal severity, NIS2 significance, DORA major-incident classification, GDPR personal-data-breach/risk assessment, contractual notice, or other applicable regime).
- Decision-maker's name/role and accountable approving authority where required.
- Decision timestamp (UTC), facts available at that time, criteria applied, rationale and confidence/known gaps.
- Outcome, rejected alternatives and reason for non-applicability/non-notification where relevant.
- Required next action, named owner, due time (UTC) and escalation path.
- Review trigger and next review time; record subsequent changes as new entries, never overwrite the prior decision.

Keep regulatory tests separate. A SIEM alert or supplier notification does not automatically establish the legal awareness trigger for every regime. Legal/Compliance and the relevant accountable function validate applicability and clock calculations.

### 3. Action and regulatory communication register
For every action and external update, record:
- Action/communication ID, Incident ID, owner and approver.
- Recipient organisation, authority or stakeholder; channel and contact role.
- Regime/contractual basis and purpose.
- Draft, approval, dispatch, receipt and acknowledgement timestamps (UTC).
- Exact version/document reference sent, secure transmission reference and delivery/acknowledgement evidence.
- Content summary, outstanding questions, next update deadline and accountable owner.
- If no notification is made, the decision ID, rationale, approver and review condition.

Never infer that a draft was submitted. Preserve the final transmitted version and proof of receipt separately from working drafts.

### 4. Evidence register and preservation
Assign each item a unique Evidence ID linked to the Incident ID. Record:
- Description, source system/device/account, collection method and collector.
- Collection timestamp (UTC), time source/time-zone context, and any clock drift or uncertainty.
- Original filename/path, file type, size and cryptographic hash (prefer SHA-256 or an organisation-approved stronger algorithm).
- Original location, preserved master location, working-copy location and access classification.
- Transfer, access, copy, analysis, export and disposal events, each with actor, timestamp, purpose and authorisation.
- Chain-of-custody handovers, signatures/approvals and any exceptions.
- Legal hold status, retention trigger, approved retention schedule reference and authorised disposal approval.

Preserve originals read-only where practicable. Analyse verified working copies. Recalculate and compare hashes after transfer and before/after forensic examination; document mismatches and investigate them. Use access-controlled, encrypted storage with audit logging and tamper-evident or immutable/WORM controls where available. Restrict access to named roles on a need-to-know basis and review access periodically.

### 5. Retention, privacy and legal hold
Do not invent a universal retention period. The records owner, Legal, Privacy/DPO and relevant business owner must map each evidence category to the organisation's approved retention schedule, applicable statutory/sectoral duties, contractual requirements and litigation/regulatory hold rules. Record the applicable trigger (for example, incident closure, submission, contract termination or legal hold release), review date and disposal authority.

Suspend routine deletion when a valid legal, regulatory, investigation or litigation hold applies. Preserve the hold instruction, scope, custodian list, start/release approvals and any periodic review. At release, document the authorised disposition. Minimise personal data, segregate especially sensitive material, protect third-party information and document lawful access/sharing decisions.

### 6. Audit-ready closure gate
Do not close the incident record until the incident commander and accountable governance owner confirm:
- Classification decisions and changes are attributable, time-stamped and reasoned.
- Each regulatory/contractual assessment has an owner, deadline calculation, submission evidence or approved non-notification rationale.
- Every external update has a recipient, approver, exact sent version and delivery evidence.
- Evidence items have IDs, hashes, custody history, access controls and retention/hold metadata.
- Actions, exceptions, lessons learned and residual risks have owners and due dates.
- The final report and closure approval are linked to the canonical Incident ID.

### 7. Tabletop acceptance test
Use synthetic data only. The exercise passes when participants can:
1. Trace one Incident ID from initial alert through classification, decision log, evidence register and final report.
2. Identify who made and approved each classification, when, on what facts and under which criteria.
3. Produce the exact regulator update version, recipient, dispatch time and acknowledgement.
4. Verify a sample evidence hash and reconstruct every custody transfer and access event.
5. Explain the applicable retention schedule, legal-hold status and authorised disposal route without inventing a retention period.
6. Demonstrate that corrections preserve the original entry and create a new attributable record.

Record test results, gaps, action owners and target dates. Do not use real credentials, production personal data or live regulator portals in the exercise.

## Français

### Objet et principe opérationnel
Ce playbook relie la réponse technique, la cellule de crise, l'évaluation réglementaire et la gestion défendable des preuves. Utilisez un identifiant canonique unique pour le dossier, la chronologie, les décisions de classification, le journal des actions, le registre des preuves et les communications réglementaires. Conservez les sources originales ; les corrections doivent être ajoutées et attribuables.

Ce document est pédagogique. Avant toute utilisation opérationnelle, adaptez-le aux politiques approuvées de l'entité, au droit applicable, aux contrats, aux procédures des autorités et au calendrier de conservation des documents.

### 1. Dossier canonique d'incident
Créez le dossier dès que l'événement est accepté pour investigation. Attribuez un identifiant unique et non réutilisable (par exemple IR-AAAA-NNNN). Consignez :
- Identifiant d'incident et identifiants des incidents parents/enfants en cas de fusion ou de division.
- Entité juridique, service métier, système, zone géographique et responsable métier concernés.
- Responsable de l'incident, responsable du dossier, responsable technique, contacts Juridique/Conformité, DPO si nécessaire et responsable de la communication.
- Gravité, statut, date de création et dernière mise à jour (UTC).
- Liens vers la chronologie, le journal des décisions, le journal des actions, le registre des preuves, les dossiers fournisseurs et chaque transmission réglementaire.

Ne placez pas de données personnelles sensibles, identifiants, jetons ou éléments forensiques non nécessaires dans le résumé général. Stockez les preuves à accès restreint dans le dépôt approuvé et référencez-les par identifiant de preuve.

### 2. Classification et journal des décisions
Consignez chaque classification initiale, réévaluation, escalade et décision de clôture dans une entrée distincte, non écrasable. Chaque entrée comprend :
- Identifiant de décision et identifiant d'incident.
- Type de décision et régime (gravité interne, caractère significatif NIS2, classification DORA en incident majeur, violation/risque RGPD, notification contractuelle ou autre régime applicable).
- Nom/fonction du décideur et autorité approbatrice responsable lorsque nécessaire.
- Horodatage de décision (UTC), faits disponibles à cet instant, critères appliqués, justification et niveau de confiance/points inconnus.
- Résultat, options écartées et motif de non-applicabilité/non-notification le cas échéant.
- Action suivante, responsable nominatif, échéance (UTC) et voie d'escalade.
- Déclencheur de réexamen et prochaine date de revue ; toute évolution devient une nouvelle entrée, sans écraser la décision précédente.

Évaluez séparément chaque régime. Une alerte SIEM ou une notification fournisseur ne détermine pas automatiquement le fait générateur juridique de tous les régimes. Juridique/Conformité et la fonction responsable valident l'applicabilité et le calcul des délais.

### 3. Registre des actions et communications réglementaires
Pour chaque action et mise à jour externe, consignez :
- Identifiant d'action/communication, incident, responsable et approbateur.
- Organisation destinataire, autorité ou partie prenante ; canal et fonction du contact.
- Fondement réglementaire/contractuel et finalité.
- Horodatages UTC de rédaction, approbation, envoi, réception et accusé de réception.
- Version exacte du document transmis, référence de transmission sécurisée et preuve de livraison/accusé.
- Résumé du contenu, questions en attente, échéance de mise à jour suivante et responsable.
- En l'absence de notification, identifiant de décision, justification, approbateur et condition de réexamen.

Ne déduisez jamais qu'un brouillon a été transmis. Conservez séparément la version finale envoyée et la preuve de réception, distinctement des brouillons.

### 4. Registre et préservation des preuves
Attribuez à chaque élément un identifiant de preuve unique lié à l'incident. Consignez :
- Description, système/appareil/compte source, méthode de collecte et collecteur.
- Horodatage UTC, contexte de source horaire/fuseau et éventuel décalage ou incertitude.
- Nom/chemin d'origine, type, taille et empreinte cryptographique (SHA-256 de préférence ou algorithme plus robuste approuvé par l'organisation).
- Emplacement d'origine, dépôt maître préservé, copie de travail et classification d'accès.
- Événements de transfert, accès, copie, analyse, export et destruction, avec acteur, horodatage, finalité et autorisation.
- Transferts de chaîne de traçabilité, signatures/approbations et exceptions.
- Statut de gel juridique, déclencheur de conservation, référence au calendrier approuvé et autorisation de destruction.

Préservez les originaux en lecture seule lorsque cela est possible. Analysez des copies de travail vérifiées. Recalculez et comparez les empreintes après transfert et avant/après examen forensique ; documentez et examinez toute divergence. Utilisez un stockage chiffré à accès contrôlé, avec journalisation et mécanismes inviolables ou immuables/WORM lorsqu'ils sont disponibles. Limitez l'accès aux fonctions nominativement autorisées selon le besoin d'en connaître et révisez périodiquement les accès.

### 5. Conservation, vie privée et gel juridique
N'inventez pas de durée universelle de conservation. Le responsable des archives, Juridique, le DPO/Privacy et le responsable métier doivent associer chaque catégorie de preuve au calendrier de conservation approuvé, aux obligations légales/sectorielles, aux contrats et aux règles de gel liées aux enquêtes ou contentieux. Consignez le fait générateur applicable (par exemple clôture de l'incident, transmission, fin du contrat ou levée du gel), la date de revue et l'autorité de destruction.

Suspendez les suppressions ordinaires lorsqu'un gel juridique, réglementaire, d'enquête ou contentieux valide s'applique. Conservez l'instruction de gel, son périmètre, la liste des détenteurs, les approbations de début/levée et les revues périodiques. À la levée, documentez le sort autorisé des éléments. Minimisez les données personnelles, séparez les éléments particulièrement sensibles, protégez les informations de tiers et documentez les décisions d'accès/partage licites.

### 6. Conditions de clôture auditables
Ne clôturez pas le dossier avant confirmation du responsable d'incident et du responsable de gouvernance :
- Les décisions de classification et leurs évolutions sont attribuables, horodatées et motivées.
- Chaque évaluation réglementaire/contractuelle possède un responsable, un calcul de délai, une preuve de transmission ou une justification approuvée de non-notification.
- Chaque mise à jour externe possède un destinataire, un approbateur, la version exacte envoyée et une preuve de livraison.
- Les preuves possèdent des identifiants, empreintes, historique de traçabilité, contrôles d'accès et métadonnées de conservation/gel.
- Les actions, exceptions, retours d'expérience et risques résiduels ont des responsables et des échéances.
- Le rapport final et l'approbation de clôture sont liés à l'identifiant canonique de l'incident.

### 7. Test d'acceptation en exercice
Utilisez uniquement des données synthétiques. L'exercice est réussi lorsque les participants peuvent :
1. Retracer un identifiant d'incident depuis l'alerte initiale jusqu'à la classification, au journal des décisions, au registre des preuves et au rapport final.
2. Identifier qui a pris et approuvé chaque classification, à quel moment, sur quels faits et selon quels critères.
3. Produire la version exacte de la mise à jour réglementaire, son destinataire, son heure d'envoi et son accusé de réception.
4. Vérifier une empreinte de preuve et reconstituer chaque transfert de garde et événement d'accès.
5. Expliquer le calendrier de conservation applicable, le statut du gel juridique et la procédure de destruction autorisée sans inventer de durée.
6. Démontrer que les corrections préservent l'entrée originale et créent un nouvel enregistrement attribuable.

Consignez les résultats, lacunes, responsables des actions et échéances. N'utilisez aucun véritable identifiant, donnée personnelle de production ou portail réglementaire réel pendant l'exercice.
