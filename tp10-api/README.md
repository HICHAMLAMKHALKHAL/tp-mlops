# TP10 ? API REST s?curis?e

## D?marrage (PowerShell, depuis tp10-api)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:API_KEY = (python -c "import secrets; print(secrets.token_urlsafe(32))")
uvicorn api.main:app --port 8000
```
HTTPS local : `python -m trustme -d certs`, puis uvicorn avec `--port 8443 --ssl-certfile certs/server.pem --ssl-keyfile certs/server.key`. Cl? inject?e dans l'environnement, jamais dans l'image. Le reverse proxy TLS est requis en d?ploiement r?el.

## Contrat
`GET /health`; `GET /v1/model-info`; `POST /v1/predict`, en-t?te `X-API-Key`. Benali (1800,30,4,1) ? 0.8899. R?ponses 401 sans cl?, 422 pour sch?ma invalide, 429 apr?s la limite.

## Comparaison et charge
Flask : `flask --app api.flask_app run --port 5000`; FastAPI : `uvicorn api.fastapi_app:app --port 8000`. Lancer `python -m pytest -q` et `python tests/charge.py URL 200 20 CLE`. Mesures ? consigner dans bilan-tp10.md sur la machine d'ex?cution.

`api/brouillon.py` et Dockerfile.mauvais sont des exemples p?dagogiques vuln?rables, isol?s et explicitement interdits de d?ploiement. Dockerfile utilise un utilisateur sans privil?ges.
