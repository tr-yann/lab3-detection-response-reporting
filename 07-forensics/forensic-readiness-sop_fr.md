[🇬🇧 Read in English](forensic-readiness-sop_en.md) | 🇫🇷 Version Française

# SOP de Préparation Forensique (DFIR)

## L'Objectif
Lorsqu'un incident de sécurité se produit, le SOC doit contenir la menace, mais il doit également préserver les preuves pour les procédures judiciaires ou RH. Cette SOP définit l'Ordre de Volatilité.

## L'Ordre de Volatilité
Les preuves doivent être collectées du plus volatil au moins volatil :
1. **CPU et Cache** (Perdu en quelques secondes).
2. **RAM (Mémoire)** (Perdue au redémarrage). *Crucial pour trouver des malwares sans fichier.*
3. **Connexions Réseau** (Perdues à la déconnexion).
4. **Processus en cours** (Perdus au redémarrage).
5. **Stockage Disque** (Persistant, mais facilement altérable).
6. **Logs** (Sauvegardés à distance, mais peuvent être supprimés).

## La Règle d'Or : Ne pas Éteindre
Si une machine est compromise, ne débranchez pas la prise. Cela détruit la RAM. Utilisez plutôt des outils EDR pour isoler la machine du réseau, mais maintenez-la sous tension.

## Procédure de Collecte de Preuves
1. Prenez une capture d'écran (montre la note de rançon ou les processus actifs).
2. Utilisez un outil comme `winpmem` ou `LiME` pour extraire la RAM vers une clé USB sécurisée.
3. Créez une image forensique du disque en utilisant `FTK Imager` ou `dd`.
4. Documentez la Chaîne de Traçabilité (Qui l'a touché, quand, où et pourquoi).
