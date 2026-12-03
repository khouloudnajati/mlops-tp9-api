
# TP09 — Déploiement et sécurisation d'une API REST de détection de fraude

## Présentation du projet

Ce projet s'inscrit dans le cadre du module Déploiement d'IA (MLOps) de la 5e année Intelligence Artificielle et Science des Données à l'EMSI Rabat.

L'objectif est de construire, tester, optimiser et sécuriser une API REST permettant de détecter les transactions frauduleuses à partir d'un modèle de Machine Learning Random Forest.

Le projet compare une API volontairement vulnérable à une version sécurisée afin de démontrer l'importance des bonnes pratiques de sécurité dans le déploiement des modèles d'intelligence artificielle.

## Objectifs

- Comparer Flask et FastAPI.
- Construire une API REST de prédiction.
- Valider les données avec Pydantic.
- Réaliser des tests automatiques avec Pytest.
- Mesurer la latence et le débit de l'API.
- Optimiser les performances avec plusieurs workers.
- Sécuriser les communications avec HTTPS.
- Protéger les accès et les secrets.
- Conteneuriser l'application avec Docker.
- Simuler des attaques dans un environnement local contrôlé.

## Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Développement |
| Flask | API de comparaison |
| FastAPI | API REST |
| Uvicorn | Serveur ASGI |
| Pydantic | Validation des données |
| Scikit-learn | Modèle Random Forest |
| Pandas | Traitement des données |
| Joblib | Chargement du modèle |
| Pytest | Tests automatiques |
| Requests | Requêtes HTTP et HTTPS |
| Trustme | Certificats TLS locaux |
| Docker | Conteneurisation |
| Git et GitHub | Gestion des versions |

## Architecture du projet

```text
mlops-tp9-api/
├── api/
│   ├── main.py
│   ├── main_lent.py
│   ├── brouillon.py
│   └── main_securisee.py
├── attaques/
│   ├── espion.py
│   ├── deviner_cle.py
│   ├── entrees_piegees.py
│   ├── inonder.py
│   └── provoquer_erreur.py
├── tests/
│   ├── test_api.py
│   └── charge.py
├── models/              # Local, exclu de Git
├── certs/               # Local, exclu de Git
├── appel.py
├── flask_app.py
├── fastapi_app.py
├── Dockerfile
├── Dockerfile.mauvais
├── requirements.txt
├── bilan-tp09.md
├── .dockerignore
├── .gitignore
└── README.md
```

## Modèle de Machine Learning

Le modèle utilisé est un Random Forest entraîné pour détecter les transactions frauduleuses.

Les variables utilisées sont :

| Variable | Description |
|---|---|
| montant | Montant de la transaction en MAD |
| anciennete | Ancienneté du compte en mois |
| freq_24h | Nombre d'opérations durant les dernières 24 heures |
| nuit | Indicateur de transaction nocturne (0 ou 1) |

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/khouloudnajati/mlops-tp9-api.git
cd mlops-tp9-api
```

### 2. Créer un environnement virtuel

Sous Windows PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Installer les dépendances

```powershell
pip install -r requirements.txt
pip install flask pytest httpx requests trustme python-dotenv
```

### 4. Ajouter le modèle

Créer le dossier models et y placer le modèle model.pkl obtenu lors des TP précédents.

```text
models/model.pkl
```

Le modèle n'est pas publié sur GitHub, conformément aux consignes du TP.

### 5. Générer une clé API

```powershell
python -c "import secrets; open('.env', 'w').write('API_KEY=' + secrets.token_urlsafe(32))"
```

### 6. Générer les certificats TLS

```powershell
python -m trustme -d certs
```

## Lancement de l'API

### API standard

```powershell
python -m uvicorn api.main:app --port 8000
```

Documentation Swagger :

http://127.0.0.1:8000/docs

### API sécurisée avec HTTPS

```powershell
python -m uvicorn api.main_securisee:app --port 8443 --env-file .env --ssl-certfile certs/server.pem --ssl-keyfile certs/server.key
```

Documentation Swagger :

https://127.0.0.1:8443/docs

Les certificats générés localement sont destinés aux tests et non à une utilisation en production.

## Endpoints de l'API

| Méthode | Endpoint | Description |
|---|---|---|
| GET | /health | Vérification de l'état du service |
| GET | /v1/model-info | Informations sur le modèle |
| POST | /v1/predict | Prédiction de fraude |

Dans la version sécurisée, les endpoints model-info et predict nécessitent une clé API.

## Exemple de prédiction

Données envoyées :

```json
{
  "montant": 1800,
  "anciennete": 30,
  "freq_24h": 4,
  "nuit": 1
}
```

Exemple de réponse obtenue :

```json
{
  "fraude": true,
  "probabilite": 0.8899,
  "version_modele": "1.0.0",
  "id_requete": "2523f330"
}
```

Le modèle détecte une transaction frauduleuse avec une probabilité estimée de 88,99 %.

### Tester l'API sécurisée

```powershell
$CLE = (Get-Content .env).Split("=")[1]

python appel.py GET https://127.0.0.1:8443/health

python appel.py POST https://127.0.0.1:8443/v1/predict --cle $CLE
```

## Tests automatiques

```powershell
python -m pytest tests/ -v
```

Résultat obtenu :

- 5 tests réussis.
- Vérification du fonctionnement de l'API.
- Vérification de la validation des entrées.
- Vérification du format des réponses.

## Résultats des tests de performance

| Configuration | Requêtes/s | Médiane (ms) | p95 (ms) |
|---|---:|---:|---:|
| Modèle chargé une seule fois | 32 | 27,5 | 54,2 |
| Modèle rechargé à chaque appel | 15 | 62,3 | 94,0 |
| 1 processus, 20 clients | 36 | 539,8 | 713,8 |
| 2 processus, 20 clients | 91 | 215,9 | 319,8 |

### Analyse

- Le chargement unique du modèle réduit la latence médiane de 55,9 %.
- L'utilisation de deux workers multiplie le débit par environ 2,53.
- Les tests de charge permettent de détecter des problèmes de performance non identifiés par les tests fonctionnels.

## Les huit pratiques de sécurité

| Pratique | API vulnérable | API sécurisée |
|---|---|---|
| HTTPS | Clé et données lisibles en HTTP | Communication HTTPS |
| Authentification | Clé faible trouvée en 11 essais | 14 tentatives refusées |
| Protection des secrets | Clé visible dans l'image Docker | Clé absente de l'image |
| Validation | 3 réponses 200 et 3 erreurs 500 | 6 réponses 422 |
| Limitation du débit | 100 requêtes acceptées | 60 acceptées et 40 refusées |
| Gestion des erreurs | Informations internes exposées avant correction | Erreurs contrôlées |
| Moindre privilège | Exécution en root | Exécution avec utilisateur app |
| Journalisation | Clé et données exposées | Journalisation sans clé ni données brutes |

## Codes HTTP observés

| Code | Signification |
|---|---|
| 200 | Requête réussie |
| 401 | Authentification invalide |
| 404 | Ressource inexistante |
| 405 | Méthode HTTP non autorisée |
| 422 | Données invalides |
| 429 | Limite de débit dépassée |
| 500 | Erreur interne du serveur |

## Déploiement avec Docker

### Construire l'image sécurisée

```powershell
docker build -t fraude-api:securisee .
```

### Lancer le conteneur

```powershell
docker run -d --name securisee -p 127.0.0.1:8082:8000 --env-file .env fraude-api:securisee
```

### Vérifier le conteneur

```powershell
docker ps
docker logs securisee
docker exec securisee whoami
```

L'utilisateur du conteneur sécurisé est app et non root.

### Tester la prédiction

```powershell
$CLE = (Get-Content .env).Split("=")[1]

python appel.py POST http://127.0.0.1:8082/v1/predict --cle $CLE
```

Ce conteneur utilise HTTP pour les tests locaux. En production, HTTPS doit être configuré au niveau du serveur ou d'un reverse proxy.

### Arrêter le conteneur

```powershell
docker rm -f securisee
```

## Protection des fichiers sensibles

Les éléments suivants sont exclus du dépôt GitHub :

- .env
- certs/
- models/
- .venv/
- __pycache__/
- .pytest_cache/

La clé API est générée localement et injectée au démarrage de l'application.

## Limites et perspectives

- Utiliser Redis pour partager le compteur de requêtes entre plusieurs workers.
- Limiter les tentatives d'authentification invalides.
- Utiliser un gestionnaire de secrets en production.
- Configurer des certificats TLS reconnus.
- Mettre en place une supervision centralisée et des alertes.

## Bilan du TP

Les mesures de performance et les résultats des huit pratiques de sécurité sont disponibles dans :

[bilan-tp09.md](bilan-tp09.md)

## Conclusion

Ce projet démontre l'importance de combiner Machine Learning, développement d'API, optimisation des performances et sécurité.

Les résultats obtenus montrent que FastAPI, Pydantic et Docker permettent de construire une API de prédiction plus fiable et mieux protégée contre les attaques simulées.

## Contexte académique

- **Réalisé par :** Khouloud Najati
- **Établissement :** École Marocaine des Sciences de l'Ingénieur — EMSI Hassan, Rabat
- **Filière :** 5e année Intelligence Artificielle et Science des Données
- **Groupe :** 5IASDR5
- **Module :** Déploiement d'IA (MLOps)
- **Encadrante :** Pr. Hafssa Naciri
- **Année universitaire :** 2026-2027

## Avertissement

Ce projet est réalisé à des fins pédagogiques. Les scripts de simulation d'attaques sont exclusivement destinés aux tests dans un environnement local autorisé. La version vulnérable ne doit jamais être déployée en production.
