[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 3

## Ce qui a bien fonctionné
- **Mapping de la Convergence Réglementaire :** La matrice de classification a rendu très claires les exigences qui se chevauchent de NIS2, DORA et du RGPD. C'est le document le plus précieux pour un responsable SOC confronté à un incident réel.
- **Modèles pratiques :** Les modèles inspirés des exigences ANSSI, ACPR et CNIL fournissent une base structurée pour traduire les constats techniques en éléments de déclaration. Il ne s'agit ni de formulaires officiels ni de déclarations prêtes à transmettre ; une validation juridique et réglementaire propre à l'entité est nécessaire.
- **Automatisation :** Le YAML SOAR décrit un flux décisionnel proposé ; il ne bloque pas automatiquement les menaces dans ce lab. Une mesure de confinement automatisée nécessiterait des intégrations testées, des étapes d'approbation, une supervision et des contrôles de retour arrière. Aucune réduction du MTTR n'est revendiquée.

## Ce que je ferais différemment
- **Tester le Flux :** J'organiserais un exercice sur table. Je présenterais un incident simulé à l'équipe et mesurerais le temps qu'il faut pour le classer à l'aide de la matrice et remplir les trois rapports.
- **Sources de Logs :** La configuration actuelle utilise les logs Linux standard. Dans un environnement financier de production, j'intégrerais également les logs AWS CloudTrail et Microsoft Entra ID pour une couverture plus large.

## Risques Résiduels
- Les règles de détection dans ce lab sont basiques. Un environnement de production nécessite une chasse aux menaces continue et un réglage fin pour réduire le taux de faux positifs.
- Les modèles de déclaration sont rédigés mais n'ont pas été examinés par un conseiller juridique ou le DPO. Dans un scénario réel, le service juridique doit valider toutes les communications externes.

## Prochaines Étapes
- Aller au-delà des labs individuels et consolider le portfolio. Rédiger un article résumant comment les trois labs (Risque, Architecture Cloud et SecOps) se combinent pour former une stratégie de cybersécurité complète.

## Note sur les preuves et l'interprétation

Les modèles de rapport constituent des bases structurées, et non des déclarations réglementaires prêtes à transmettre. Leur utilisation exige une revue juridique propre à l'entité, la confirmation de l'autorité compétente et des preuves. Le YAML SOAR est une spécification de workflow de référence ; il ne bloque pas automatiquement les menaces dans le lab déployé. Ne revendiquer aucune réduction du MTTR sans référence mesurée et exercice reproductible.
