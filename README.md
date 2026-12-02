# TP09 – Déploiement et sécurisation d'une API REST

## Objectif

Déployer et sécuriser un modèle Random Forest de détection de fraude bancaire.

## Technologies utilisées

- Python
- FastAPI et Flask
- Scikit-learn et Joblib
- Pytest
- Docker
- Trustme et HTTPS
- Authentification par clé API

## Récupération du modèle

Le modèle n'est pas versionné sur GitHub. Pour le récupérer depuis le projet `fraude-api`, exécuter dans PowerShell :

```powershell
New-Item -ItemType Directory -Force models
Copy-Item ..\fraude-api\models\model.pkl models\model.pkl
```

## Installation

```powershell
pip install -r requirements.txt
```

## Configuration

Copier `.env.example` vers `.env` et définir une clé API locale.

## Lancement de l'API

```powershell
python -m uvicorn main:app --port 8004
```

Documentation Swagger : http://127.0.0.1:8004/docs

## Résultats

- Prédiction : 1 (fraude).
- Probabilité de fraude : 88,99 %.
- Authentification : HTTP 401 sans clé ou avec une clé incorrecte, HTTP 200 avec une clé valide.
- HTTPS local : validé.
- Déploiement Docker sécurisé : validé.

## Sécurité

Les clés API, les certificats privés et le modèle sont exclus du versionnement Git. Les certificats locaux sont réservés aux tests et ne doivent pas être utilisés en production.