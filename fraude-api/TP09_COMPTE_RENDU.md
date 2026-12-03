# TP09 — Conteneurs et Kubernetes

## Environnement et livrables

Le dossier contient le modèle entraîné, une API FastAPI, le client de charge, les fichiers Docker et Kubernetes, les mesures et journaux recueillis pendant les manipulations.

## Compte rendu

1. Une image est le modèle immuable contenant système, dépendances et code; un conteneur est une instance exécutée de l'image. Modifier `api/main.py` ne change pas un conteneur existant: il faut reconstruire l'image, la transférer dans kind, puis mettre à jour le Deployment.
2. `==` fixe les versions pour rendre la construction reproductible. Un modèle joblib dépend des formats et classes de scikit-learn; une version différente peut produire un avertissement, une erreur de désérialisation ou des résultats différents. Le modèle a été entraîné avec scikit-learn 1.9.1.
3. Reconstruction après modification du code: bon ordre, **2,49 s**; Dockerfile mal ordonné, deuxième reconstruction **181,01 s** (première reconstruction mal ordonnée: 160,57 s). Dans le bon ordre, la couche `pip install` reste en cache puisque `requirements.txt` n'a pas changé. Dans le mauvais ordre, `COPY . .` change sa couche parent et fait réexécuter l'installation. Le temps observé inclut le débit réseau variable.
4. `RUN` exécute une commande pendant la construction; `CMD` définit la commande de démarrage par défaut. `--host 0.0.0.0` écoute sur toutes les interfaces du conteneur. `EXPOSE` ne publie pas le port sur l'hôte; `docker run -p 8000:8000` ou un Service/port-forward est nécessaire.
5. Le Deployment maintient le nombre de pods et remplace les pods en échec. Le Service fournit une adresse stable et répartit les appels vers les pods sélectionnés. `app: fraude-api` est le label partagé. Un selector `app: fraude` ne trouverait aucun endpoint.
6. `0/1` signifie que le conteneur tourne mais que la probe n'a pas encore déclaré le pod prêt; `1/1` signifie qu'il peut recevoir le trafic. Sans readinessProbe, le pod 2.1 défectueux pourrait recevoir du trafic et faire échouer les requêtes.
7. Pendant la mise à jour vers 2.0: **0 erreur**, avec 209 réponses v1.0 et 231 réponses v2.0 observées pendant le basculement. Le client a ensuite reçu 547 réponses v2.0 et 0 erreur pendant le test de la release 2.1 cassée. `preStop: sleep 5` laisse au Service le temps de retirer le pod des endpoints et aux requêtes en cours de se terminer.
8. Mesures des avantages:

| Avantage | Mesure / constat |
|---|---|
| Cohérence | Même entrée: probabilité 0.8899 en Docker et dans Kubernetes. |
| Portabilité | `docker save` puis `docker load` conserve l'ID d'image; le tar est supprimé après vérification. |
| Évolutivité | Scale de 2 à 4 pods; Kubernetes a recréé le pod supprimé et a maintenu 4 réplicas. Le client a reçu 69 réponses réparties sur quatre pods, sans erreur. |

## Résultats observés

- Docker: `/health` répond, `/predict` donne `fraude: true` et `probabilite: 0.8899`; le corps incomplet renvoie HTTP 422.
- Kubernetes: mêmes résultats; le champ `hote` contient le nom du pod.
- Client sur 2 pods: 107 réponses, 0 erreur; sur 4 pods: 69 réponses réparties sur quatre pods, 0 erreur.
- Auto-réparation: le pod supprimé a été recréé et le nombre de pods est revenu à 4.
- Rollout 1.0 → 2.0: coexistence temporaire des versions, puis seule 2.0; zéro erreur mesurée.
- Release 2.1: `CrashLoopBackOff` causé par `models/modele.pkl` absent; les pods 2.0 ont continué de servir. `rollout undo` a rétabli 2.0.

Les commandes et sorties sont archivées dans `evidence/`. Le sujet demande des captures d'écran; les sorties textuelles conservées ici documentent les mêmes contrôles.
