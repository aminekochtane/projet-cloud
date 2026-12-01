# Application web (Flask) + PostgreSQL avec Docker Compose

## Objectif
Déployer une liste de tâches (Flask) et sa base PostgreSQL avec Docker Compose,
avec persistance des données et configuration par variables d'environnement.

## Architecture
- `web` : application Flask (image construite depuis `app/Dockerfile`), port 5000
- `db` : PostgreSQL 16 (image officielle), volume nommé `pgdata`
- Réseau interne créé par Compose : `web` joint la base via le nom `db`
- Le service `web` démarre après que `db` soit `healthy` (healthcheck)

## Installation
1. Prérequis : Docker et Docker Compose v2
2. Cloner le dépôt puis copier la configuration :
   cp .env.example .env
3. Modifier les valeurs dans `.env`

## Lancement
docker compose up -d --build
docker compose ps

## Accès
http://IP_DE_LA_VM:5000
(en NAT VirtualBox : redirection du port 5000, puis http://localhost:5000)

## Test de persistance
1. Ajouter des tâches dans l'application
2. docker compose down
3. docker compose up -d
4. Les tâches sont toujours présentes (volume `projet-cloud_pgdata`)
Attention : `docker compose down -v` supprime le volume et les données.

## Commandes utiles
docker compose logs -f
docker compose restart
docker volume ls
