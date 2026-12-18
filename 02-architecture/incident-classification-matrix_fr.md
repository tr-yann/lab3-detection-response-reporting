[Read in English](incident-classification-matrix_en.md) | Version Française

# Matrice de classification et de déclaration des incidents

## 1. Évaluations réglementaires distinctes
Un incident peut déclencher plusieurs analyses juridiques, mais les critères, dates de prise de connaissance, seuils, destinataires et délais ne sont pas interchangeables. Pour une entité financière relevant de DORA, celui-ci constitue l'acte sectoriel spécifique pour les exigences qui se recoupent en matière de gestion et de déclaration des incidents TIC. Ne pas créer automatiquement une déclaration NIS2 parallèle pour une obligation déjà couverte par DORA. Évaluer séparément les obligations relatives aux violations de données personnelles au titre du RGPD.

## 2. Critères de classification

| Évaluation | Question principale | Circuit de déclaration |
|---|---|---|
| Incident majeur lié aux TIC au sens de DORA | L'événement répond-il aux critères de classification DORA, notamment en matière d'impact sur les services critiques, les clients, les contreparties, les données, la durée, la zone géographique et l'impact économique ? | Autorité compétente DORA concernée, déterminée selon l'agrément de l'entité et son dispositif de supervision |
| Incident significatif au sens de NIS2 | L'entité et l'incident relèvent-ils du champ de déclaration NIS2 après application de la règle sectorielle DORA et de la transposition française ? | Autorité nationale compétente ou CSIRT concerné, uniquement lorsqu'une obligation NIS2 distincte s'applique |
| Violation de données personnelles au sens du RGPD | Des données personnelles ont-elles été détruites, perdues, altérées, divulguées ou consultées de manière accidentelle ou illicite ? La violation est-elle susceptible d'engendrer un risque pour les personnes ? | CNIL lorsque le seuil de notification du responsable de traitement est atteint ; information des personnes lorsque le seuil de risque élevé est atteint |

## 3. Délais de déclaration

1. **Notification initiale DORA :** dès que possible, dans les quatre heures suivant la classification en incident majeur lié aux TIC et au plus tard 24 heures après la prise de connaissance de l'incident par l'entité.
2. **Rapport intermédiaire DORA :** dans les 72 heures suivant la notification initiale ; transmettre les mises à jour sans retard injustifié lorsque des informations importantes évoluent et lorsque les activités normales sont rétablies.
3. **Rapport final DORA :** au plus tard un mois après le rapport intermédiaire ou, le cas échéant, après sa dernière mise à jour.
4. **NIS2 (uniquement lorsqu'une obligation de déclaration NIS2 distincte s'applique) :** alerte précoce sous 24 heures, notification d'incident sous 72 heures et rapport final sous un mois. Ne pas appliquer ces délais comme un second circuit de déclaration pour la même obligation d'une entité financière déjà couverte par DORA.
5. **RGPD :** notifier l'autorité de contrôle sans retard injustifié et, si possible, dans les 72 heures après avoir pris connaissance d'une violation de données personnelles susceptible d'engendrer un risque pour les personnes. Informer les personnes concernées sans retard injustifié si la violation est susceptible d'engendrer un risque élevé.

## 4. Flux de décision
1. Détecter l'événement et consigner séparément la première alerte et l'évaluation de la prise de connaissance par l'entité.
2. Évaluer si l'événement constitue un incident lié aux TIC et s'il répond aux critères DORA d'incident majeur ; consigner l'heure de classification et transmettre les rapports à l'autorité compétente concernée dans les délais DORA applicables.
3. Déterminer si une obligation de déclaration NIS2 distincte demeure applicable après analyse de la règle lex specialis DORA et du droit français. Ne pas présumer que l'ANSSI est le destinataire de toute déclaration d'une entité financière.
4. Évaluer si une violation de données personnelles s'est produite, à quelle date le responsable de traitement en a pris connaissance et si le seuil de risque RGPD est atteint ; notifier la CNIL et les personnes concernées lorsque cela est requis.
5. Conserver des décisions, preuves, horodatages, déclarations et accusés de réception distincts pour chaque régime juridique.

Cette matrice constitue une aide à la décision et ne remplace pas la vérification de la législation en vigueur, des normes techniques réglementaires, des autorités françaises compétentes et de l'agrément réel de l'entité.
