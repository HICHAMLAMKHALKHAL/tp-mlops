# TPs MLOps 1 a 7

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

Les workflows Orange et KNIME du TP5 ne sont pas construits sur ce poste et leurs captures manquent. Le TP6 H2O-3 n'est pas execute; Java 17 est disponible, mais le paquet H2O telecharge un serveur Java d'environ 280 Mo. Les scripts sont prepares dans `src/`; les syntheses et reponses sont dans `reports/`.
