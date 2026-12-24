# TPs MLOps 1 a 11

Projet realise dans `tp-mlops` avec Python 3.11, Java 17 et PowerShell.

## Lancer les interfaces locales

L'environnement est dans `.venv`. Pour les commandes :

```powershell
.\.venv\Scripts\Activate.ps1
```

Les services demarres pendant la realisation sont accessibles ici :

- MLflow : http://127.0.0.1:5000
- Prefect : http://127.0.0.1:4200
- Node-RED : http://127.0.0.1:1880
- API du modele manuel : http://127.0.0.1:8000/invocations
- API FLAML : http://127.0.0.1:8101/invocations

Le worker Prefect `pool-tp` et le monitoring Node-RED tournent aussi. Pour relancer le pipeline : `python flow_mlops.py`. Le pipeline DVC se rejoue avec `dvc repro`; le stockage local est `C:\\dvcstore`.

