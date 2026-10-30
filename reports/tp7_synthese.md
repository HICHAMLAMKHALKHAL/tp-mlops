# Synthese TP7

| Outil | Declencheur | Modifiable par | Echec | Versionnement | Usage |
|---|---|---|---|---|---|
| Prefect | calendrier, API, commande | equipe Python/operations | etat Failed, reprises configurees, journaux | code Python + configuration versionnee | orchestrer des traitements longs et recurrents |
| Node-RED | evenement, minuterie, bouton, erreur HTTP | equipe via interface graphique | catch, alerte et journal d'incident | export JSON + Git | relier visuellement services et evenements |
| CI (GitHub Actions/GitLab CI) | commit ou pull request | equipe developpement | tests bloquants et journaux du job | fichier YAML de pipeline + code | valider le code a chaque changement |

Prefect sert les workflows de traitement, Node-RED relie des evenements aux services, et la CI valide le code lors des changements. Ils sont complementaires.
