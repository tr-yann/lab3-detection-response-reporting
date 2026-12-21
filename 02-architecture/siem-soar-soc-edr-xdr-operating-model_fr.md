[Read in English](siem-soar-soc-edr-xdr-operating-model_en.md) | Version Française

# Modèle Opérationnel SIEM, SOAR, SOC, EDR et XDR

## 1. Modèle opérationnel du SOC
- **Niveau 1 :** triage, validation des alertes, filtrage des faux positifs, création de tickets.
- **Niveau 2 :** investigation, corrélation, recommandation de confinement, escalade.
- **Niveau 3 :** détection avancée, threat hunting, analyse malware, ingénierie de détection.
- **Manager SOC :** SLA, métriques, effectifs, gouvernance des escalades, reporting.

## 2. RACI

| Activité | SOC T1 | SOC T2 | SOC T3 | Manager SOC | IT Ops | CISO |
|---|---|---|---|---|---|---|
| Triage des alertes | R | C | I | A | I | I |
| Investigation | C | R | C | A | C | I |
| Confinement | I | C | R | A | R | I |
| Ingénierie de détection | I | C | R | A | I | I |
| Escalade incident majeur | I | C | C | R | C | A |
| Contribution reporting réglementaire | I | I | C | R | I | A |

## 3. SLA et escalade
- Critique : triage 15 min, escalade 30 min, confinement cible 1 h.
- Élevé : triage 30 min, escalade 1 h, confinement cible 4 h.
- Moyen : triage 4 h, confinement cible 24 h.
- Passation de quart : incidents ouverts, approbations en attente, anomalies, watchlist.

La structure des niveaux, les attributions RACI et les objectifs de délai ci-dessus sont des exemples illustratifs de modèle opérationnel, et non des exigences universelles d'effectifs ni des délais réglementaires. Les valider au regard des horaires de service, volumes d'alertes, criticité métier, contraintes de sécurité, délégations et ressources de réponse disponibles avant adoption. Désigner un directeur d'incident et un responsable opérationnel pour chaque processus de réponse.

## 4. Architecture SIEM
- Collecte : agents endpoint, syslog, logs cloud, identité, capteurs réseau, applications.
- Normalisation : modèle ECS ou CEF, enrichissement actifs et identités.
- Stockage : chaud, tiède, froid avec rétention alignée NIS2, DORA et obligations légales.
- Détection : règles de corrélation, seuils, anomalies, correspondance threat intelligence.
- Sortie : alertes, cas, tableaux de bord, piste d'audit.

## 5. Architecture SOAR
- Orchestration de playbooks et gestion de cas.
- Enrichissement : threat intelligence, criticité, contexte identité, réputation.
- Actions : blocage IP, désactivation compte, isolation hôte, quarantaine fichier, ticket.
- Garde-fous : les actions destructives ou impactantes exigent une validation humaine.
- Versionnement, tests et rollback des playbooks.

## 6. Télémétrie EDR et confinement
- Télémétrie : création processus, ligne de commande, fichier, registre, réseau, mémoire, contexte utilisateur.
- Confinement : isolation réseau, arrêt processus, quarantaine, réponse live.
- Preuves : préserver la mémoire avant redémarrage, horodater les actions.
- Limites : ne couvre pas les PLC OT ni les équipements legacy non gérés.

## 7. Corrélation XDR
- Corrélation endpoint, identité, email, réseau, cloud et SaaS.
- Mapper les détections sur MITRE ATT&CK.
- Utiliser le contexte multi-domaine pour réduire les faux positifs et augmenter la confiance.

## 8. Métriques clés
- MTTD, MTTR, backlog alertes, taux de faux positifs, taux d'automatisation, couverture ATT&CK.

