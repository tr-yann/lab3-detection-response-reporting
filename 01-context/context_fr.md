[Read in English](context_en.md) | Version Française

# Contexte : Détection, réponse et déclaration réglementaire

## Problématique métier
Une entité financière réglementée doit développer une capacité de centre opérationnel de sécurité (SOC). Le défi consiste à détecter et traiter les incidents tout en appliquant les critères de déclaration distincts prévus par DORA et le RGPD. NIS2 doit également être pris en compte lorsqu'il s'applique, mais DORA constitue l'acte juridique sectoriel spécifique pour les exigences qui se recoupent en matière de gestion des risques TIC et de notification des incidents des entités financières relevant de son champ. Une même obligation de déclaration couverte par DORA ne doit pas être dupliquée sous la forme d'une déclaration NIS2 sans fondement juridique distinct.

## Contraintes réglementaires
- **DORA (règlement (UE) 2022/2554), articles 17 à 19 :** gestion et classification des incidents liés aux TIC, ainsi que déclaration des incidents majeurs liés aux TIC à l'autorité compétente concernée.
- **Règlement délégué (UE) 2025/301 de la Commission, article 5 :** notification initiale dès que possible, dans les quatre heures suivant la classification en incident majeur et au plus tard 24 heures après la prise de connaissance par l'entité ; rapport intermédiaire dans les 72 heures suivant la notification initiale ; rapport final au plus tard un mois après le rapport intermédiaire ou sa dernière mise à jour.
- **NIS2 (directive (UE) 2022/2555), article 23 :** l'alerte précoce sous 24 heures, la notification d'incident sous 72 heures et le rapport final sous un mois s'appliquent lorsque les obligations de déclaration NIS2 sont applicables. Pour les entités financières relevant de DORA, celui-ci remplace les exigences NIS2 qui se recoupent en matière de gestion des risques et de notification des incidents.
- **RGPD, articles 33 et 34 :** notifier l'autorité de contrôle sans retard injustifié et, si possible, dans les 72 heures après avoir pris connaissance d'une violation de données personnelles susceptible d'engendrer un risque pour les personnes. Informer les personnes concernées sans retard injustifié lorsque la violation est susceptible d'engendrer un risque élevé.

## Critères de réussite
1. **Détection :** un environnement SIEM local fonctionnel ingère les journaux et déclenche des alertes associées aux techniques MITRE ATT&CK.
2. **Automatisation :** les playbooks facilitent le confinement, avec validation humaine pour les actions destructrices ou susceptibles d'affecter l'activité.
3. **Classification :** une matrice de décision distingue les obligations DORA, les éventuelles obligations NIS2 applicables et l'évaluation des violations de données au titre du RGPD.
4. **Déclaration :** les modèles identifient l'autorité compétente et le délai applicables au statut réglementaire réel de l'entité ; les noms des autorités et les canaux de transmission doivent être confirmés avant toute utilisation opérationnelle.

## Périmètre
- Inclus : ingestion des journaux de terminaux Linux, cas d'usage de détection de force brute et de déplacements impossibles, actions de réponse contrôlées et workflows de déclaration.
- Exclus : déploiement d'agents EDR à grande échelle, threat hunting et opérations SOC managées 24/7.

Il s'agit d'un environnement de formation et de portfolio, et non d'une détermination juridique ni d'un service opérationnel de déclaration réglementaire.
