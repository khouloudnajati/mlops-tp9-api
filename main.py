
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
from dotenv import load_dotenv
from pathlib import Path
import os
import secrets
import joblib
import pandas as pd

# Chargement de la clé API
load_dotenv(
    dotenv_path=Path(__file__).parent / ".env",
    override=True
)
API_KEY = os.getenv("API_KEY")

app = FastAPI(title="API de détection de fraude")

# Authentification
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)

def verifier_cle(api_key: str = Depends(api_key_header)):
    if not API_KEY or not api_key or not secrets.compare_digest(api_key, API_KEY):
        raise HTTPException(
            status_code=401,
            detail="Clé API invalide ou manquante"
        )

# Chargement du modèle
model_path = Path(__file__).parent / "models" / "model.pkl"
model = joblib.load(model_path)

class Transaction(BaseModel):
    montant: float
    anciennete: int
    freq_24h: int
    nuit: int

@app.get("/")
def accueil():
    return {"message": "API de fraude opérationnelle"}

@app.get("/health")
def health():
    return {
        "status": "OK",
        "modele": type(model).__name__
    }

@app.post("/predict", dependencies=[Depends(verifier_cle)])
def predict(transaction: Transaction):
    data = pd.DataFrame([transaction.model_dump()])

    prediction = int(model.predict(data)[0])
    probabilite = float(model.predict_proba(data)[0][1])

    return {
        "prediction": prediction,
        "probabilite_fraude": round(probabilite, 4)
    }
