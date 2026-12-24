import joblib,pandas as pd
from flask import Flask, jsonify, request
app=Flask(__name__); model=joblib.load('models/model.pkl')
@app.get('/health')
def health(): return jsonify(statut='ok')
@app.post('/predict')
def predict():
 d=request.get_json(); X=pd.DataFrame([d])[['montant','anciennete','freq_24h','nuit']]
 p=float(model.predict_proba(X)[0,1]); return jsonify(fraude=p>0.5,probabilite=round(p,4))
