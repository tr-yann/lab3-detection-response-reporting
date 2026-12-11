[🇬🇧 Read in English](context_en.md) | 🇫🇷 Version Française

# Contexte : Détection, Réponse et Déclaration Multi-Réglementaire

## Le Problème Métier
Une entité financière réglementée doit construire une capacité de Centre Opérationnel de Sécurité (SOC). Le principal défi n'est pas seulement de détecter les attaques, mais de naviguer dans les exigences de déclaration qui se chevauchent de trois réglementations européennes distinctes. Une seule attaque par rançongiciel peut nécessiter une alerte précoce à l'agence nationale de cybersécurité, un rapport détaillé au régulateur financier et une notification de violation à l'autorité de protection des données.

## Contraintes Réglementaires
- **NIS2 Article 23** : Exige une alerte précoce dans les 24 heures après avoir pris connaissance d'un incident significatif.
- **DORA Articles 17 à 19** : Exige la classification des incidents liés aux TIC et la déclaration aux autorités financières compétentes.
- **RGPD Articles 33 et 34** : Exige la notification d'une violation de données personnelles à l'autorité de contrôle dans les 72 heures.

## Critères de Succès
1. **Détection** : Un environnement SIEM local fonctionnel qui ingère les logs et déclenche des alertes basées sur les techniques MITRE ATT&CK.
2. **Automatisation** : Des playbooks de réponse automatisés qui contiennent la menace sans intervention humaine pour les attaques courantes.
3. **Classification** : Une matrice claire qui aide l'équipe SOC à décider quels régulateurs doivent être notifiés et quand.
4. **Déclaration** : Des modèles prêts à l'emploi qui satisfont les exigences légales spécifiques de l'ANSSI, de l'ACPR et de la CNIL.

## Périmètre
- Inclus : Ingestion de logs depuis des terminaux Linux, détection de force brute et de voyage impossible, blocage automatisé et workflows de déclaration réglementaire.
- Exclus : Déploiement d'agents EDR à grande échelle, threat hunting et opérations SOC managées 24/7.

