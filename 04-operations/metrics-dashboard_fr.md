[🇬🇧 Read in English](metrics-dashboard_en.md) | 🇫🇷 Version Française

# Tableau de Bord des Métriques

Pour prouver l'efficacité du SOC, nous devons mesurer les performances. Nous suivons quatre métriques clés.

## 1. Temps Moyen de Détection (MTTD)
- **Cible** : Moins de 15 minutes pour les alertes critiques.
- **Mesure** : La différence entre l'horodatage de l'événement et celui de l'alerte dans Wazuh.

## 2. Temps Moyen de Réponse (MTTR)
- **Cible** : Moins de 1 heure pour les alertes critiques.
- **Mesure** : La différence entre l'horodatage de l'alerte et celui du confinement (lorsque le playbook automatisé bloque l'IP).

## 3. Taux de Faux Positifs
- **Cible** : Moins de 20 pour cent.
- **Mesure** : Le nombre d'alertes clôturées comme faux positifs divisé par le nombre total d'alertes.

## 4. Rapidité de Déclaration Réglementaire
- **Alerte précoce NIS2 24h** : Suivi comme respecté ou manqué.
- **Notification NIS2 72h** : Suivi comme respecté ou manqué.
- **Notification de violation RGPD 72h** : Suivi comme respecté ou manqué.

