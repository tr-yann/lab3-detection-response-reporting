# Detection rule assurance and response safety / Assurance des règles de détection et sécurité de la réponse

## Purpose / Objectif

This work package strengthens detection engineering with static validation of custom Wazuh rule metadata and explicit safety gates for an illustrative SSH brute-force response workflow.

Ce livrable renforce l'ingénierie de détection par la validation statique des métadonnées des règles Wazuh personnalisées et par des garde-fous explicites pour un workflow illustratif de réponse aux attaques par force brute SSH.

## Rule assurance / Assurance des règles

The static validator checks XML well-formedness, custom rule ID range and uniqueness, severity range, description quality, classification groups, MITRE ATT&CK technique syntax, correlation thresholds, source-IP correlation and field-match completeness.

Le validateur statique vérifie la bonne formation XML, la plage et l'unicité des identifiants de règles personnalisées, le niveau de sévérité, la qualité des descriptions, les groupes de classification, la syntaxe des techniques MITRE ATT&CK, les seuils de corrélation, la corrélation par IP source et la complétude des correspondances de champs.

Passing static validation does not execute a rule, validate Wazuh decoder behaviour, prove telemetry availability, measure false positives or demonstrate detection effectiveness. Those require event replay, controlled lab execution, analyst review and documented test evidence.

La réussite de la validation statique n'exécute pas une règle, ne valide pas le comportement des décodeurs Wazuh, ne prouve pas la disponibilité de la télémétrie, ne mesure pas les faux positifs et ne démontre pas l'efficacité de la détection. Ces éléments nécessitent le rejeu d'événements, une exécution contrôlée en laboratoire, une revue analyste et des preuves de test documentées.

## Detection use-case contract / Contrat d'un cas d'usage de détection

For each rule, maintain: threat hypothesis; ATT&CK technique; log source and required fields; prerequisites and data latency; correlation logic; severity rationale; false-positive hypotheses; test events; expected alert; analyst triage steps; owner; review date; retirement criteria.

Pour chaque règle, maintenir : hypothèse de menace ; technique ATT&CK ; source de journaux et champs requis ; prérequis et latence des données ; logique de corrélation ; justification de sévérité ; hypothèses de faux positifs ; événements de test ; alerte attendue ; étapes de triage analyste ; responsable ; date de revue ; critères de retrait.

## Response safety / Sécurité de la réponse

The reference playbook is fail-closed. It validates that the source address is public and routable, checks protected allowlists, requires a successful reputation lookup, requires explicit analyst approval, applies a time-limited block and schedules automatic rollback. Approval, change reference, expiry and rollback result are recorded.

Le playbook de référence fonctionne en mode fermé en cas d'erreur. Il vérifie que l'adresse source est publique et routable, contrôle les listes d'autorisation protégées, exige une recherche de réputation réussie, impose une approbation explicite de l'analyste, applique un blocage limité dans le temps et programme le retour arrière automatique. L'approbation, la référence de changement, l'expiration et le résultat du retour arrière sont consignés.

The action names are illustrative integration contracts. The repository does not implement a production firewall connector, reputation service, ticketing integration or approval engine. No real IP blocking is performed by tests. A production workflow requires authenticated connectors, role-based approval, allowlist ownership, emergency override, rollback monitoring, audit logging and change-management approval.

Les noms d'actions constituent des contrats d'intégration illustratifs. Le dépôt n'implémente pas de connecteur pare-feu de production, de service de réputation, d'intégration de ticketing ou de moteur d'approbation. Aucun blocage réel d'adresse IP n'est effectué par les tests. Un workflow de production nécessite des connecteurs authentifiés, une approbation par rôles, la propriété des listes d'autorisation, une procédure de dérogation d'urgence, la supervision du retour arrière, la journalisation d'audit et l'approbation de gestion des changements.

## Pathways / Parcours

- Employment: detection engineering and SOC leadership, rule quality and response governance.
- Consulting: detection maturity review, use-case validation, response safety and operating-model advisory.
- Doctoral research: organisational determinants of detection effectiveness and human oversight in incident response.
- Institutional/international: threat information sharing and cross-organisation incident coordination.
- Enterprise: resilient security operations and risk-informed investment.

- Emploi : ingénierie de détection et direction SOC, qualité des règles et gouvernance de la réponse.
- Conseil : revue de maturité de détection, validation des cas d'usage, sécurité de la réponse et conseil en modèle opérationnel.
- Recherche doctorale : déterminants organisationnels de l'efficacité de détection et supervision humaine dans la réponse aux incidents.
- Institutionnel/international : partage d'informations sur les menaces et coordination inter-organisations.
- Entreprise : opérations de sécurité résilientes et investissement fondé sur les risques.
