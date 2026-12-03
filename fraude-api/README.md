# Lancement local

```powershell
docker build -t fraude-api:1.0 .
docker run --rm -p 8000:8000 fraude-api:1.0
```

API: `GET /health`, `POST /predict`, documentation: `/docs`. Les manifests Kubernetes sont dans `k8s/`; les preuves et le compte rendu sont dans `evidence/` et `TP09_COMPTE_RENDU.md`.
