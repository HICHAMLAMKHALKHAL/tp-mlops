import os
os.environ.setdefault("API_KEY", "test")
from fastapi.testclient import TestClient
from api.main import app
client=TestClient(app); BENALI={'montant':1800,'anciennete':30,'freq_24h':4,'nuit':1}
def test_health(): assert client.get('/health').json()['modele_charge']
def test_benali():
 r=client.post('/v1/predict',json=BENALI,headers={'X-API-Key':'test'}); assert r.status_code==200 and r.json()['probabilite']==0.8899
def test_negative(): assert client.post('/v1/predict',json={**BENALI,'montant':-5},headers={'X-API-Key':'test'}).status_code==422
def test_unknown(): assert client.post('/v1/predict',json={**BENALI,'pays':'MA'},headers={'X-API-Key':'test'}).status_code==422
def test_auth(): assert client.post('/v1/predict',json=BENALI).status_code==401
