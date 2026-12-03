# TPs MLOps 1 a 8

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

## Resultats locaux

- Donnees : 5 000 lignes et 568 fraudes.
- TP1 : F1 des cinq configurations = 0.6634, 0.8549, 0.8636, 0.8669, 0.8636; meilleur modele inscrit dans MLflow.
- TP2 : pipeline accepte a F1=0.8636; modele volontairement degrade refuse a F1=0.2013.
- TP3 : trois versions de `fraude`, aliases staging/production, rollback et API HTTP testes.
- TP4 : DVC initialise, remote local configure, pipeline rejoue, cache et experience verifies.
- TP5 : reference F1=0.7407; FLAML (10/60/120 s) F1=0.8736/0.8636/0.8636.
- TP6 : FLAML inscrit et servi, F1=0.8441; latences medianes mesurees a 31.4 ms (manuel) et 6.6 ms (FLAML).
- TP7 : Prefect accepte et refuse selon le seuil, planification et worker configures; Node-RED declenche Prefect et journalise la panne du service dans `reports/alertes.log`.

## Etapes qui demandent encore des applications graphiques

Le TP8 inclut scripts, metriques, figures, fiche modele et reponses dans `src/`, `reports/` et `MODEL_CARD_TP08.md`. Orange 3.40 et Explain 0.6.11 sont presents. Pour ouvrir le workflow avec ses widgets Explain, depuis le projet : `$env:PYTHONPATH = (Get-Location).Path; & "C:\Program Files\Orange\Scripts\orange-canvas.exe" --config src.orange_tp8_config.Config workflows\explication-tp8.ows`. Le calcul reproductible est `"C:\Program Files\Orange\python.exe" src\orange_tp8.py`. Capture du workflow : `reports/orange_workflow.png`; figure des contributions calculees : `reports/orange_prediction.png`.
