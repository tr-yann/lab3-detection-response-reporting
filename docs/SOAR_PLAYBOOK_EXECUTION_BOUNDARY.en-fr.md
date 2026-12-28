# SOAR Playbook Execution Boundary / Limites d'exécution des playbooks SOAR

## English

The file `03-implementation/brute-force-playbook.yaml` is a **reference workflow specification**, not an executable SOAR integration. Its action names (such as `parse_alert`, `virustotal_lookup`, `firewall_block`, `slack_notify`, `jira_create` and `append_yaml`) describe adapter contracts. This repository does not include or configure the corresponding orchestration engine, API clients, credentials, firewall connector or ticketing integration.

Before enabling any action in a real environment, implement and test the relevant adapter; authenticate with a dedicated least-privilege identity; validate and normalize source IPs; apply allowlists and protected-network exclusions; require human approval where the impact warrants it; make actions idempotent; record decision and execution evidence; and define timeout, failure, rollback and emergency-unblock procedures.

The Wazuh Compose deployment and its CI configuration validation do not execute this SOAR playbook. Treat the playbook as an architectural and governance artefact until an end-to-end integration test proves otherwise.

## Français

Le fichier `03-implementation/brute-force-playbook.yaml` est une **spécification de workflow de référence**, et non une intégration SOAR exécutable. Les noms d'actions (`parse_alert`, `virustotal_lookup`, `firewall_block`, `slack_notify`, `jira_create` et `append_yaml`) décrivent des contrats d'adaptateurs. Ce dépôt ne fournit ni ne configure le moteur d'orchestration correspondant, les clients API, les identifiants, le connecteur pare-feu ou l'intégration de gestion des tickets.

Avant d'activer une action dans un environnement réel, développer et tester l'adaptateur concerné ; utiliser une identité dédiée aux privilèges minimaux ; valider et normaliser les adresses IP sources ; appliquer des listes d'autorisation et des exclusions pour les réseaux protégés ; exiger une approbation humaine lorsque l'impact le justifie ; rendre les actions idempotentes ; conserver les preuves des décisions et des exécutions ; et définir les délais d'attente, les procédures en cas d'échec, le retour arrière et le déblocage d'urgence.

Le déploiement Wazuh via Compose et la validation de configuration CI n'exécutent pas ce playbook SOAR. Considérer ce dernier comme un artefact d'architecture et de gouvernance tant qu'un test d'intégration de bout en bout n'a pas apporté de preuve contraire.
