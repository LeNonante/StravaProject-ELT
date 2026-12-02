> [!IMPORTANT]
> **Ce dépôt a déménagé.** Le projet Altarun (application et pipeline de données réunis, historique complet conservé) continue sur **[github.com/Groulor/Altarun](https://github.com/Groulor/Altarun)**. Ce dépôt n'est plus mis à jour.

# StravaProject-ELT

## Structure du fichier .env

Le fichier `.env` contient les variables d'environnement nécessaires au fonctionnement du projet :

- **BIGQUERY_DATASET_ID** : id de la base de donnée BigQuery
- **BIGQUERY_TABLE** : id de la table cible de la DB bigquery

- **STRAVA_CLIENT_ID** : id du client api strava
- **STRAVA_CLIENT_SECRET** : Secret du client strava

- **APP_API_URL** : URL de l'API de l'app (ALTARUN)

## Fichier credentials.json
Ce fichier doit être placé à la racine du projet. Il contient les credentials de Google Cloud nécessaires pour l'authentification et l'accès aux services Google Cloud utilisés par le projet.
