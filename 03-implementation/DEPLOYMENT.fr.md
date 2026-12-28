# Déploiement local de Wazuh 5.0.0

Ce lab utilise le déploiement mono-nœud officiel de Wazuh Docker 5.0.0. Il s'agit d'un environnement de formation local, et non d'une architecture de référence pour la production. Tous les ports de service publiés sont liés à l'interface loopback.

## Prérequis de l'hôte

- Docker Engine et Docker Compose v2.
- Hôte Linux disposant, à titre pratique, d'au moins 4 cœurs CPU, 8 Go de RAM et 50 Go d'espace disque libre pour ce lab mono-nœud.
- Définir `vm.max_map_count=262144` sur l'hôte Linux qui exécute Docker.
- Maintenir l'hôte Docker à jour et limiter l'accès au répertoire du projet.

## 1. Préparer les certificats et les identifiants

Depuis la racine du dépôt :

```bash
cd 03-implementation
cp .env.example .env
chmod 600 .env
bash setup_wazuh.sh
```

Le script de préparation télécharge l'utilitaire de certificats Wazuh 5.0.0 depuis le dépôt officiel de paquets Wazuh, crée les certificats correspondant aux noms d'hôtes Compose locaux et génère des mots de passe uniques pour l'Indexer, le Manager et le Dashboard conformément à la politique de mots de passe Wazuh.

Les identifiants générés sont enregistrés dans `config/credentials/` ; les certificats sont stockés sous `config/`. Ces éléments sont des secrets locaux exclus de Git. Conserver les fichiers d'identifiants de manière sécurisée : ils sont nécessaires pour retrouver les mots de passe générés. Ne pas les committer ni les publier dans les journaux CI.

La configuration de certificat par défaut utilise `127.0.0.1` et le nom DNS Compose `wazuh.manager`. Elle est destinée aux agents locaux et à l'accès API local uniquement. Si des agents doivent se connecter depuis un autre hôte, modifier `config.yml` avec l'adresse joignable et le nom DNS de l'hôte Docker avant d'exécuter le script, puis régénérer les certificats.

## 2. Démarrer la pile

```bash
docker compose --env-file .env pull
docker compose --env-file .env up -d
docker compose --env-file .env ps
```

Attendre que les contrôles de santé de l'Indexer et du Manager indiquent un état sain avant d'utiliser le Dashboard. Le premier démarrage peut prendre plusieurs minutes pendant l'initialisation des services.

## 3. Accéder au Dashboard

Ouvrir `https://127.0.0.1:8443`. Le nom d'utilisateur administrateur est `admin`. Récupérer localement le mot de passe généré :

```bash
grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' config/credentials/indexer.env | cut -d= -f2-
```

Le Dashboard utilise un certificat généré localement. Le navigateur peut signaler que ce certificat n'est pas approuvé publiquement ; vérifier son empreinte et utiliser cet accès uniquement sur l'hôte local du lab.

## 4. Valider le déploiement

- Vérifier que les conteneurs Indexer, Manager et Dashboard restent sains.
- Vérifier que le Dashboard est accessible uniquement via loopback.
- Enrôler un agent local de test et confirmer sa connexion.
- Générer un événement de test, confirmer son indexation et vérifier que la règle locale montée produit l'alerte attendue.
- Conserver comme preuves l'identifiant de l'alerte, son horodatage, l'identifiant de règle et les informations pertinentes sur l'état de santé des conteneurs.

Une vérification réussie de `docker compose config` valide uniquement la configuration YAML et l'interpolation des variables. Elle ne prouve pas que les certificats, les identifiants, la base de sécurité de l'Indexer ou les services sont opérationnels. Le déploiement ne doit pas être présenté comme vérifié en exécution tant que ces contrôles n'ont pas été réalisés sur un hôte Docker.

## 5. Arrêter et nettoyer

```bash
docker compose --env-file .env down
```

Cette commande arrête les conteneurs, mais conserve les volumes nommés et les identifiants locaux. Ne pas ajouter `-v`, sauf si la suppression des données et index du lab est volontaire. Archiver de manière sécurisée ou supprimer les identifiants et certificats générés lors de la mise hors service du lab.