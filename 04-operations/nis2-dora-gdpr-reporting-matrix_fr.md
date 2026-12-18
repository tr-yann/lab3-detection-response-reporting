[Read in English](nis2-dora-gdpr-reporting-matrix_en.md) | Version Française

# Matrice de déclaration des incidents NIS2, DORA et RGPD

## Un incident, des analyses juridiques distinctes
Un même événement peut déclencher plusieurs analyses juridiques. Pour chacune, consignez séparément la décision d'applicabilité, le fait générateur, l'horodatage, le calcul du délai, le responsable et la preuve de transmission. Une alerte SIEM est un signal d'investigation ; elle ne constitue pas automatiquement l'horodatage juridique de prise de connaissance pour tous les régimes.

**Interaction DORA/NIS2 :** pour une entité financière relevant du champ de DORA, celui-ci constitue l'acte juridique sectoriel de l'Union pour les exigences qui se recoupent en matière de gestion des risques TIC et de déclaration des incidents. Ne créez pas de déclaration NIS2 parallèle pour une même obligation déjà couverte par DORA. Évaluez séparément toute obligation NIS2 résiduelle distincte. Pour les entités ou services ne relevant pas de DORA, appliquez NIS2 lorsque l'entité et l'incident entrent dans son champ.

| Régime | Fait générateur pertinent | Destinataire | Délai | Preuves principales |
|---|---|---|---|---|
| NIS2 | L'entité concernée prend connaissance d'un incident significatif | CSIRT ou autorité compétente désignée par la transposition nationale | Alerte précoce sans retard injustifié et dans les 24 h ; notification d'incident dans les 72 h ; rapport final dans le mois suivant la notification. Si l'incident est toujours en cours, fournir un rapport d'avancement puis transmettre le rapport final dans le mois suivant sa gestion. | Justification de la prise de connaissance, évaluation du caractère significatif, alerte, notification, mises à jour et rapport final |
| DORA | L'entité financière prend connaissance d'un incident lié aux TIC ; sa classification comme majeur détermine également le délai du rapport initial | Autorité financière compétente, déterminée selon l'agrément et le dispositif de supervision de l'entité | Rapport initial dès que possible, dans les 4 h suivant la classification comme majeur et au plus tard 24 h après la prise de connaissance ; rapport intermédiaire dans les 72 h suivant la notification initiale ; rapport final dans le mois suivant le rapport intermédiaire ou sa dernière mise à jour. | Heure de prise de connaissance, heure et justification de classification, notifications et accusés de réception |
| RGPD, article 33 | Le responsable du traitement prend connaissance de l'existence d'une violation de données personnelles | Autorité de contrôle compétente | Sans retard injustifié et, si possible, dans les 72 h suivant la prise de connaissance par le responsable du traitement, sauf si la violation est peu susceptible d'engendrer un risque pour les personnes ; tout retard doit être motivé. | Justification de la prise de connaissance, analyse de la violation et des risques, décision de notification et preuve d'envoi |

## Notifications des fournisseurs et sous-traitants
- Consignez la date à laquelle le fournisseur ou sous-traitant a eu connaissance de l'incident, la date d'envoi de son alerte, sa réception par l'organisation et l'accusé de réception.
- Un sous-traitant doit notifier au responsable du traitement une violation de données personnelles dans les meilleurs délais après en avoir pris connaissance. L'évaluation du responsable du traitement et son propre délai au titre de l'article 33 doivent être documentés séparément.
- L'heure de prise de connaissance du fournisseur ne remplace pas automatiquement l'évaluation de la prise de connaissance de l'entité réglementée au titre de NIS2 ou DORA. Il faut examiner les faits, les clauses contractuelles et le droit applicable.
- Les délais contractuels de notification constituent des exigences opérationnelles d'escalade. Ils ne transfèrent ni ne suspendent la responsabilité réglementaire de l'entité.
- Lorsque la déclaration DORA est externalisée, l'entité financière demeure responsable du respect des obligations de déclaration.

## Registre chronologique minimal de l'incident
Consignez chaque événement en UTC, avec sa source et son auteur :
1. Première alerte technique et système source.
2. Première analyse humaine et triage initial.
3. Prise de connaissance du fournisseur ou sous-traitant, envoi et réception de sa notification.
4. Prise de connaissance par l'entité de l'incident TIC ou cyber, avec les faits justifiant cette appréciation.
5. Évaluation du caractère significatif NIS2 et heure de décision, le cas échéant.
6. Heure de classification DORA comme incident majeur, critères et décideur, le cas échéant.
7. Prise de connaissance par le responsable du traitement d'une violation de données personnelles et analyse du risque au titre de l'article 33.
8. Chaque décision juridique ou réglementaire, escalade, transmission et accusé de réception.

Ne modifiez pas rétroactivement les horodatages. Si une heure est incertaine, consignez l'estimation, son degré de confiance, la source et le motif. Préservez l'alerte originale et les métadonnées des messages.

## Contrôles opérationnels
- Calculez chaque délai à partir du fait générateur propre au régime concerné, et non d'un champ générique « début de l'incident ».
- Menez les évaluations applicables en parallèle ; n'attendez pas la classification d'une autorité avant d'évaluer les autres régimes.
- Escaladez vers les équipes Juridique, Conformité, le DPO, la cellule de crise et la direction.
- Conservez des rapports et canaux de transmission distincts lorsque cela est requis.
- Documentez toute décision motivée de non-applicabilité ou de non-notification.
- Réévaluez les décisions à mesure que de nouveaux éléments apparaissent et conservez chaque version.

## Sources et périmètre
Cette matrice pédagogique synthétise la directive (UE) 2022/2555, le règlement (UE) 2016/679, article 33, le règlement (UE) 2022/2554 et le règlement délégué (UE) 2025/301. La transposition nationale, les règles sectorielles, les procédures des autorités compétentes et l'applicabilité à chaque entité doivent être vérifiées avant toute utilisation opérationnelle. Ce document ne constitue pas un avis juridique.
