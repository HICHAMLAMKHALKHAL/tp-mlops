# D?monstrateur volontairement vuln?rable : ne jamais d?ployer.
import logging, joblib, pandas as pd
from fastapi import FastAPI, Header, HTTPException
logging.basicConfig(level=logging.INFO)
log=logging.getLogger('brouillon'); model=joblib.load('models/model.pkl'); app=FastAPI(debug=True)
CLE_API='admin'
@app.post('/v1/predict')
def predict(data:dict, x_api_key:str|None=Header(default=None)):
    if x_api_key != CLE_API: raise HTTPException(401,'cl? invalide')
    log.info('cle=%s donnees=%s',x_api_key,data)
    X=pd.DataFrame([data])[['montant','anciennete','freq_24h','nuit']]
    p=float(model.predict_proba(X)[0,1]); return {'fraude':p>0.5,'probabilite':round(p,4)}
