[Read in English](metrics-dashboard_en.md) | Version Française

# Tableau de bord des indicateurs SOC

## Objet et état des mesures
Ces indicateurs soutiennent la revue opérationnelle ; ils ne démontrent pas, à eux seuls, l'efficacité du SOC. Les cibles ci-dessous sont des objectifs internes illustratifs, et non des délais légaux ni des résultats mesurés. Pour chaque reporting, préciser la période, la population d'alertes, les systèmes sources, la qualité des horloges et les exclusions.

## 1. Temps moyen de détection (MTTD)
- **Cible illustrative :** moins de 15 minutes pour la population définie d'alertes critiques.
- **Définition :** délai entre l'horodatage le mieux étayé de survenance de l'événement et celui de la première détection/alerte exploitable.
- **Contrôles de mesure :** vérifier la synchronisation des horloges sources et le délai d'ingestion. Présenter la médiane et les 90e/95e percentiles en plus de la moyenne ; identifier les événements dont l'horodatage est absent ou peu fiable au lieu de les exclure silencieusement.

## 2. Délai de réponse et de confinement
Présenter ces indicateurs séparément :
- **Délai de première réponse :** entre la création de l'alerte exploitable et la première action enregistrée de l'analyste ou de l'équipe incident.
- **Délai de confinement :** entre la création de l'alerte exploitable et le confinement vérifié de l'actif, de l'identité ou de l'activité concernée.
- **Cible interne illustrative :** moins d'une heure pour la population définie d'alertes critiques, lorsque cela est opérationnellement pertinent.
- Ne pas définir le confinement comme un blocage automatique par pare-feu. Le fichier YAML SOAR du Lab 3 est une spécification de workflow de référence ; il ne constitue pas une intégration de production mise en œuvre. Consigner l'action réelle, l'autorité, la vérification et l'horodatage.

## 3. Taux de faux positifs
- **Définition :** alertes examinées et clôturées comme faux positifs divisées par l'ensemble des alertes examinées dans la même population et période.
- **Contrôles :** préciser le dénominateur, dédupliquer les alertes corrélées et distinguer les faux positifs des vrais positifs bénins, doublons et alertes non résolues. Ne publier un taux qu'après qualification par un analyste responsable.

## 4. Délais de déclaration réglementaire
Suivre séparément les décisions d'applicabilité, faits générateurs juridiques, échéances et résultats :
- **NIS2 :** alerte précoce et étapes suivantes uniquement lorsque l'entité et l'incident relèvent du champ d'application et que l'incident est significatif.
- **DORA :** rapports initial, intermédiaire et final uniquement pour une entité financière relevant de DORA et un incident TIC déclarable.
- **RGPD, article 33 :** notification uniquement lorsqu'une violation de données personnelles est susceptible d'engendrer un risque pour les personnes ; lorsqu'elle est requise, sans retard injustifié et, si possible, dans les 72 heures suivant la prise de connaissance par le responsable du traitement.

Présenter la conformité juridique séparément des objectifs internes d'escalade et de niveau de service. Le dépassement d'un objectif interne ne signifie pas automatiquement qu'un délai légal est dépassé, et inversement.

## État actuel des preuves
Le dépôt définit les concepts de mesure et des cibles illustratives. Il ne publie aucune référence chiffrée issue de la production et ne revendique aucun MTTD, délai de confinement, taux de faux positifs ou performance de déclaration réglementaire vérifiés. Ne renseigner le tableau de bord qu'à partir de registres d'incident et d'exécution conservés et reproductibles.
