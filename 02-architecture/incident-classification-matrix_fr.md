[🇬🇧 Read in English](incident-classification-matrix_en.md) | 🇫🇷 Version Française

# Matrice de Classification des Incidents

## 1. Le Défi de la Convergence
Lorsqu'un incident se produit, le SOC doit l'évaluer selon trois prismes réglementaires distincts. Un incident n'est rarement que d'un seul type. Une violation de données implique souvent une perturbation de service.

## 2. Critères de Classification

| Critère | Incident Significatif NIS2 | Incident Majeur DORA | Violation de Données RGPD |
| :--- | :--- | :--- | :--- |
| **Perturbation de Service** | Perturbation opérationnelle grave | Fonction critique affectée | Non applicable |
| **Impact Financier** | Significatif | Matériel | Non applicable |
| **Impact sur les Données** | Non applicable | Non applicable | Données personnelles compromises |
| **Parties Affectées** | Autres entités ou secteurs | Clients, contreparties | Personnes concernées |

## 3. La Chronologie de Déclaration

1. **Heure 0** : Détection et triage initial.
2. **Heure 24** : Échéance pour l'alerte précoce NIS2 à l'ANSSI.
3. **Heure 72** : Échéance pour la notification d'incident NIS2, le rapport DORA à l'ACPR et la notification de violation RGPD à la CNIL.
4. **Mois 1** : Échéance pour le rapport final NIS2.

## 4. Flux de Décision
1. Détecter l'incident.
2. Évaluer l'impact sur les données. Si des données personnelles sont compromises, le compte à rebours RGPD de 72 heures commence. Notifier la CNIL.
3. Évaluer l'impact opérationnel. Si significatif au sens de NIS2, le compte à rebours de 24 heures commence. Notifier l'ANSSI.
4. Évaluer l'impact financier. Si majeur au sens de DORA, déclarer à l'ACPR.
5. Un seul incident peut déclencher les trois. Déposer des rapports distincts pour chaque autorité.

