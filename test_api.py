import os
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

DATA = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

HEADERS = {"X-API-Key": os.environ["API_KEY"]}

def test_accueil():
    assert client.get("/").status_code == 200

def test_health():
    assert client.get("/health").status_code == 200

def test_prediction():
    r = client.post("/predict", json=DATA, headers=HEADERS)
    assert r.status_code == 200
    assert r.json()["prediction"] == 1
    assert r.json()["probabilite_fraude"] == 0.8899

def test_donnees_invalides():
    r = client.post(
        "/predict",
        json={"montant": "incorrect"},
        headers=HEADERS
    )
    assert r.status_code == 422

def test_sans_cle():
    assert client.post("/predict", json=DATA).status_code == 401

def test_mauvaise_cle():
    r = client.post(
        "/predict",
        json=DATA,
        headers={"X-API-Key": "incorrecte"}
    )
    assert r.status_code == 401