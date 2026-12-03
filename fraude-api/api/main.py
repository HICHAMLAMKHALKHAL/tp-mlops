from pathlib import Path
import os
import socket

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

VERSION = "1.0"
MODEL_PATH = Path(os.getenv("MODEL_PATH", "models/model.pkl"))
MODEL = joblib.load(MODEL_PATH)
FEATURES = ["montant", "anciennete", "freq_24h", "nuit"]
app = FastAPI(title="Fraude API", version=VERSION)

class Transaction(BaseModel):
    montant: float
    anciennete: float
    freq_24h: float
    nuit: int

@app.get("/health")
def health():
    return {"statut": "ok", "version": VERSION, "hote": socket.gethostname()}

@app.post("/predict")
def predict(transaction: Transaction):
    row = pd.DataFrame([[transaction.montant, transaction.anciennete, transaction.freq_24h, transaction.nuit]], columns=FEATURES)
    probabilities = MODEL.predict_proba(row)[0]
    fraud_index = list(MODEL.classes_).index(1)
    probability = float(probabilities[fraud_index])
    return {"fraude": bool(MODEL.predict(row)[0]), "probabilite": round(probability, 4), "version": VERSION, "hote": socket.gethostname()}
