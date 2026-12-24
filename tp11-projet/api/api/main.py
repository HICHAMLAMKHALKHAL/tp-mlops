import logging, os, secrets, time, uuid
from collections import defaultdict, deque
from pathlib import Path
import joblib, pandas as pd
from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, ConfigDict, Field
VERSION_MODELE = "1.0.0"
API_KEY = os.getenv("API_KEY", "")
LIMIT = int(os.getenv("LIMITE_PAR_MINUTE", "60"))
MODEL_PATH = Path(os.getenv("MODEL_PATH", "models/model.pkl"))
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("fraude-api")
model = joblib.load(MODEL_PATH)
app = FastAPI(title="API de d?tection de fraude", version=VERSION_MODELE, debug=False)
origins = [x.strip() for x in os.getenv('ORIGINES_WEB', '').split(',') if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=['GET','POST'], allow_headers=['Content-Type','X-API-Key'])
log.info('origines web autorisees (CORS) : %s', origins or 'AUCUNE')
class Transaction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    montant: float = Field(gt=0, le=1_000_000)
    anciennete: int = Field(ge=0, le=600)
    freq_24h: int = Field(ge=0, le=500)
    nuit: int = Field(ge=0, le=1)
class Prediction(BaseModel):
    fraude: bool
    probabilite: float
    version_modele: str
    id_requete: str
key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
windows = defaultdict(deque)
def require_key(key: str | None = Security(key_header)):
    if not API_KEY or not key or not secrets.compare_digest(key, API_KEY):
        raise HTTPException(401, "cl? d'API absente ou invalide")
    return key
def rate_limit(key: str = Depends(require_key)):
    now=time.monotonic(); q=windows[key]
    while q and now-q[0] >= 60: q.popleft()
    if len(q) >= LIMIT: raise HTTPException(429, "trop de requ?tes")
    q.append(now)
@app.get('/health')
def health(): return {'statut':'ok','modele_charge':model is not None}
@app.get('/v1/model-info', dependencies=[Depends(rate_limit)])
def model_info(): return {'version_modele':VERSION_MODELE,'variables':list(model.feature_names_in_)}
@app.post('/v1/predict', response_model=Prediction, dependencies=[Depends(rate_limit)])
def predict(t: Transaction):
    start=time.perf_counter(); p=float(model.predict_proba(pd.DataFrame([t.model_dump()]))[0,1]); rid=uuid.uuid4().hex[:8]
    log.info('prediction id=%s version=%s proba=%.4f duree_ms=%.1f',rid,VERSION_MODELE,p,(time.perf_counter()-start)*1000)
    return Prediction(fraude=p>0.5,probabilite=round(p,4),version_modele=VERSION_MODELE,id_requete=rid)
