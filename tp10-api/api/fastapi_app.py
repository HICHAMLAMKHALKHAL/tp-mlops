import joblib,pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI(); model=joblib.load('models/model.pkl')
class Transaction(BaseModel): montant:float; anciennete:int; freq_24h:int; nuit:int
@app.get('/health')
def health(): return {'statut':'ok'}
@app.post('/predict')
def predict(t:Transaction):
 p=float(model.predict_proba(pd.DataFrame([t.model_dump()]))[0,1]); return {'fraude':p>0.5,'probabilite':round(p,4)}
