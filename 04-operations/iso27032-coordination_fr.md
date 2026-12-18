[Read in English](iso27032-coordination_en.md) | Version Française

# Runbook de coordination ISO/IEC 27032

L'ISO/IEC 27032 fournit des orientations pour la coordination et le partage d'informations en cybersécurité. Elle ne crée ni autorité de déclaration universelle, ni portail unique, ni délai réglementaire général. Pendant un incident, le SOC se coordonne avec la cellule de crise, les autorités compétentes, les forces de l'ordre, les fournisseurs et les pairs sectoriels de confiance, selon le cas.

## 1. Coordination NIS2
- **Applicabilité :** confirmer que l'entité juridique et le service affectés relèvent de NIS2 et que l'incident répond aux critères de caractère significatif.
- **Destinataire :** identifier le CSIRT ou l'autorité compétente désigné par la transposition nationale applicable. Pour une entité française, vérifier le circuit compétent selon son secteur et son statut ; ne pas présumer que l'ANSSI/CERT-FR est toujours le destinataire.
- **Délais :** lorsque NIS2 s'applique, évaluer les étapes d'alerte précoce, de notification et de rapport final prévues à l'article 23 et par les procédures nationales. Consigner séparément le fait générateur et chaque échéance.
- **Preuves :** conserver la décision de périmètre, la justification de classification, le circuit de contact, les déclarations et les accusés de réception.

## 2. Coordination DORA
- **Applicabilité :** utiliser ce circuit uniquement pour une entité financière relevant de DORA et un incident lié aux TIC répondant aux critères applicables de classification et de déclaration.
- **Destinataire :** confirmer l'autorité financière compétente et le canal de déclaration à partir de l'agrément et du dispositif de supervision de l'entité. Ne pas présumer qu'il s'agit de l'ACPR, de l'AMF ou d'un portail DORA générique.
- **Délais :** appliquer les exigences de rapport initial, intermédiaire et final prévues par DORA et les normes techniques applicables, selon les horodatages de prise de connaissance et de classification en incident majeur.
- **Preuves :** conserver la décision de classification, la chronologie, les versions transmises et les accusés de réception. L'externalisation de la préparation du rapport ne transfère pas la responsabilité de l'entité financière.

## 3. Coordination RGPD
- **Applicabilité :** déterminer si une violation de données personnelles s'est produite et si elle est susceptible d'engendrer un risque pour les personnes. Évaluer séparément l'information des personnes concernées lorsqu'un risque élevé est probable.
- **Destinataire :** notifier l'autorité de contrôle compétente au titre de l'article 33 lorsque cela est requis. La CNIL n'est destinataire que si elle est l'autorité compétente pour le traitement ; examiner, le cas échéant, les règles de l'autorité chef de file.
- **Délais :** notifier sans retard injustifié et, si possible, dans les 72 heures suivant la prise de connaissance par le responsable du traitement. Motiver tout retard et transmettre des informations par étapes lorsque cela est permis.
- **Preuves :** conserver l'évaluation de la prise de connaissance, l'analyse du risque, la décision de notification et la preuve de transmission.

## 4. Partage d'informations
- Partager des indicateurs avec des pairs sectoriels ou un ISAC de confiance uniquement lorsqu'il existe une base juridique, une autorisation contractuelle et un dispositif de partage appropriés.
- Appliquer les marquages TLP et les restrictions destinataires correspondantes. Minimiser ou pseudonymiser les informations personnelles et clients ; le consentement n'est pas l'unique base juridique possible, mais le partage doit rester licite et nécessaire.
- Valider les indicateurs avant leur blocage ou leur diffusion. Consigner la source, le niveau de confiance, l'expiration, la revue des faux positifs et les restrictions.
- Documenter les communications et décisions externes dans le dossier d'incident.

Ce runbook est une aide à la coordination ; il ne constitue pas un avis juridique ni un substitut aux procédures de déclaration actuelles de l'autorité compétente.
