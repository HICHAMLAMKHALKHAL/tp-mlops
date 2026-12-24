# Variante p?dagogique de charge : recharge le mod?le dans chaque pr?diction.
import time, uuid, joblib, pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class Transaction(BaseModel): montant:float; anciennete:int; freq_24h:int; nuit:int
@app.post('/predict')
def predict(t:Transaction):
 model=joblib.load('models/model.pkl'); p=float(model.predict_proba(pd.DataFrame([t.model_dump()]))[0,1])
 return {'fraude':p>.5,'probabilite':round(p,4)}
