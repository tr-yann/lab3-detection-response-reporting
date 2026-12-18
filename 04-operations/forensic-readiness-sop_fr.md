[Read in English](forensic-readiness-sop_en.md) | Version Française

# Procédure opérationnelle de préparation forensique numérique

## Objet
Cette procédure fournit un cadre de décision pour préserver les preuves numériques pendant la réponse à incident. Les priorités de collecte dépendent de l'incident, du type de système, des exigences de sécurité et de continuité, de l'autorité juridique, des outils disponibles et du risque d'altération des preuves. Elle doit être adaptée aux procédures forensiques approuvées par l'organisation.

## 1. Décisions immédiates
1. Protéger les personnes et prévenir tout dommage physique ou opérationnel. Dans les environnements OT et critiques pour la sécurité, consulter le responsable des procédés avant toute isolation ou mise à l'arrêt.
2. Activer le responsable de l'incident et le responsable forensique. Confirmer l'autorisation, le périmètre, toute mesure de conservation juridique et les contraintes liées à la vie privée ou au droit du travail.
3. Préserver les preuves volatiles lorsque cela est proportionné et techniquement sûr. Consigner l'heure, l'opérateur, l'outil, la commande, l'état du système et toute modification provoquée par la collecte.
4. Contenir la menace au moyen de la méthode efficace la moins destructive. L'isolation réseau, le confinement EDR, la suspension de comptes et l'arrêt du système ont des conséquences opérationnelles et probatoires différentes.
5. En cas de risque immédiat pour les personnes, les systèmes de sécurité ou de dommage irréversible, appliquer la procédure d'urgence de sécurité. La préservation des preuves ne prime jamais sur la sécurité des personnes.

## 2. Volatilité des preuves
L'ordre de volatilité constitue un guide et non une séquence rigide. L'ordre réel dépend du système et des objectifs d'investigation. Les sources possibles comprennent :
1. Registres du processeur et cache, lorsque cela est pertinent et techniquement accessible.
2. RAM et autres états volatils du système.
3. Connexions réseau actives, routage et état des sessions.
4. Processus en cours, modules chargés et fichiers ouverts.
5. Fichiers temporaires, stockage local et images disque.
6. Journaux centralisés, traces d'audit cloud, sauvegardes et autres sources conservées.

Certaines sources peuvent disparaître rapidement, tandis que les journaux distants peuvent être écrasés ou conservés indépendamment. Coordonner les priorités avec le responsable forensique et préserver rapidement les traces distantes pertinentes.

## 3. Décisions relatives à l'alimentation et à l'isolation
Il n'existe pas de règle universelle imposant de maintenir sous tension ou d'éteindre immédiatement toute machine compromise. Une mise hors tension peut détruire des preuves volatiles, tandis que le maintien en fonctionnement peut permettre l'exfiltration, le chiffrement, le déplacement latéral ou une perturbation physique.

Le responsable de l'incident, le responsable forensique et le propriétaire du système doivent documenter la décision. Examiner l'isolation réseau, le confinement du terminal, la suspension contrôlée, l'acquisition à chaud ou l'arrêt selon l'activité de la menace, la sécurité, l'impact sur le service et la valeur probatoire. Ne pas déconnecter ni arrêter un équipement OT sans décision opérationnelle et de sécurité autorisée.

## 4. Collecte et intégrité des preuves
1. Consigner l'identité du système, le dépositaire, le lieu, la source horaire, le décalage d'horloge et l'état observé. Ne capturer l'écran que si cela est licite, nécessaire et sûr.
2. Utiliser des outils forensiques approuvés et du personnel formé pour l'acquisition volatile. Ne pas copier les dumps mémoire sur une clé USB ordinaire ; utiliser un stockage de preuves chiffré et à accès contrôlé.
3. Acquérir les images disque selon un processus approuvé avec protection en écriture lorsque cela est possible. Préserver l'original et analyser des copies de travail vérifiées.
4. Calculer et consigner les empreintes cryptographiques, de préférence SHA-256 ou un algorithme plus robuste approuvé par l'organisation, lors de l'acquisition et après transfert.
5. Tenir une chaîne de conservation couvrant chaque collecte, transfert, accès, copie, analyse et événement de stockage.
6. Préserver les journaux cloud, identité, EDR, pare-feu et journaux centralisés pertinents, avec leurs métadonnées de source et de conservation.

## 5. Acceptation et revue
Le dossier de preuves doit inclure l'autorisation, le plan de collecte, les versions des outils, les commandes ou procédures, les horodatages, les empreintes, les registres de conservation, les exceptions et les limites connues. Consigner toute action susceptible d'avoir modifié le système. Obtenir les revues juridique, vie privée et opérationnelle lorsque nécessaire.

*Cette procédure est un support de formation. Elle ne constitue pas un ordre universel des opérations forensiques et ne remplace pas les procédures de sécurité, juridiques ou de traitement des preuves adaptées à l'incident.*
