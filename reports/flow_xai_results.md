# TP8 — garde-fou Prefect

Exécutions locales sur Prefect Server (`127.0.0.1:4200`), le 3 décembre 2026.

| Modèle / données | État | Vérification | Run Prefect |
|---|---|---|---|
| `models/model.pkl` + `data/transactions.csv` | Completed | Montant 0,586; fréquence 0,283; ancienneté 0,264; nuit 0,194. Part de la plus forte importance: 44,2 %, sous le seuil de 60 %. | `d7791d3b-dafc-4ca6-a83d-ee054f61ad7b` |
| `models/model_fuite.pkl` + `data/transactions_fuite.csv` | Failed (attendu) | `statut_enquete` domine à 0,754; le contrôle rejette la variable non autorisée. | `813e0bb3-f601-464b-9068-d591fee7c7fb` |

La seconde exécution échoue volontairement sur `ValueError: variables non autorisees: ['statut_enquete']`.
