# TP11 ? Contr?le de fraude : API, web et mobile

## API
Dans `api/`, copier `.env.example` vers `.env` (`Copy-Item .env.example .env`), remplacer la cl? de d?monstration par une cl? al?atoire puis installer `pip install -r requirements.txt`. Lancer `uvicorn api.main:app --host 0.0.0.0 --port 8000 --env-file .env`. Contrat `POST /v1/predict`, en-t?te `X-API-Key`, champs montant/anciennete/freq_24h/nuit. Benali (1800,30,4,1) renvoie 0.8899. Origines navigateur permises : `ORIGINES_WEB=http://localhost:8081,http://localhost:8082`.

## Sites web
Flask version sans validation (d?monstration) : `cd web_flask`, `pip install flask`, `flask --app app_v1 run --port 5000`. Version valid?e : `flask --app app run --port 5000`. Django (historique via API) : `cd web_django`, `pip install -r requirements.txt`, `python manage.py migrate`, puis `python manage.py runserver 8080`. Administration : `/admin/` (cr?er le compte avec `python manage.py createsuperuser`).

## Mobile React Native / Expo
`cd app_mobile`, `npm install`, `npm run web`. Le navigateur tourne sur 8081. Sur ?mulateur Android, remplacer localhost par `10.0.2.2`; sur t?l?phone r?el, mettre l?IP LAN du poste dans `App.js`. La cl? dans un client mobile est extractible : pour une app publique, passer par une authentification utilisateur et un backend/proxy.

## Conteneur
Depuis la racine du projet : `docker build -t fraude-api:tp11 ./api`; `docker run --rm -p 8000:8000 --env-file api/.env fraude-api:tp11`.

Voir `bilan-tp11.md` pour r?ponses, tests ? ex?cuter et ?l?ments qui n?cessitent captures locales.
