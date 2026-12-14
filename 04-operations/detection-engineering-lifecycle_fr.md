[🇬🇧 Read in English](detection-engineering-lifecycle_en.md) | 🇫🇷 Version Française

# Cycle de Vie de l'Ingénierie de Détection

## Cycle de vie
1. Réception : threat intelligence, retours d'incidents, constats d'audit, nouveaux risques métier.
2. Préparation des données : vérifier source, champs, latence et couverture.
3. Développement de règle : corrélation, seuil, anomalie, correspondance threat intelligence.
4. Test : replay en lab, événements synthétiques, échantillons d'attaque connus.
5. Déploiement : règle versionnée, revue par les pairs, enregistrement du changement.
6. Réglage : analyse des faux positifs, règles d'exclusion, acceptation du risque.
7. Cartographie de couverture : techniques MITRE ATT&CK et sources de données.
8. Retrait : suppression des règles obsolètes et documentation.

## Documentation requise par cas d'usage
- Objectif et scénario de menace.
- Sources de données et champs requis.
- Logique et seuils.
- Alerte et gravité attendues.
- Gestion des faux positifs.
- Preuve de test.
- Propriétaire et date de revue.

## Métriques
- Couverture par technique ATT&CK.
- Ratio alerte/incident.
- Taux de faux positifs.
- Temps moyen de détection.
- Âge des règles et statut de revue.
