# TP10 ? Bilan et compte rendu

Les tests automatis?s sont fournis dans `tests/test_api.py`. Les mesures de latence/d?bit et les preuves de lancement doivent ?tre relev?es sur la machine de rendu ; aucune mesure simul?e n'est inscrite.

| Mesure | req/s | m?diane | p95 |
|---|---:|---:|---:|
| mod?le charg? une fois | ? mesurer | ? mesurer | ? mesurer |
| rechargement par appel | ? mesurer | ? mesurer | ? mesurer |
| 1 worker | ? mesurer | ? mesurer | ? mesurer |
| 2 workers | ? mesurer | ? mesurer | ? mesurer |

| Pratique | Attaque | Brouillon | Version s?curis?e |
|---|---|---|---|
| HTTPS | interception r?seau | HTTP lisible | TLS chiffre le transport |
| Cl? API | appels sans cl? | cl? admin faible | 401 sans cl? valide |
| Secrets | inspecter code/image | secret cod? | variable d?environnement, exclusions Git/Docker |
| Validation | valeurs hors domaine | dict accept? | Pydantic renvoie 422 |
| D?bit | rafale | sans limite | 429 (limiteur m?moire par processus) |
| Erreurs | donn?e malform?e | debug d?taill?/500 | erreurs de validation contr?l?es |
| Privil?ges | ?crire dans image | root | utilisateur 10001 non privil?gi? |
| Journal | consulter logs | cl? et payload | identifiant/version/proba/dur?e sans payload |

## Questions
1. FastAPI 422 est plus utile que Flask 500 : il indique pr?cis?ment le champ refus? et attribue l'erreur ? la requ?te.
2. 404 signifie route absente, 405 route pr?sente avec mauvaise m?thode, 422 corps pr?sent mais invalide.
3. La m?diane doit ?tre mesur?e. Les tests fonctionnels ne d?tectent pas une r?gression de performance ; il faut un test de charge.
4. Le d?bit doit ?tre mesur?. Avec plusieurs workers, chaque processus a son propre compteur m?moire, donc la limite globale n'est pas exacte ; utiliser un stockage partag? ou proxy.
5. Une cl? forte reste lisible en HTTP. Toujours combiner authentification et TLS.
6. Limiter aussi les ?checs d'authentification par IP, avec proxy/WAF ou limiteur partag?.
7. .gitignore emp?che le commit, .dockerignore emp?che l'inclusion dans le build. En production utiliser un gestionnaire de secrets ou secrets orchestrateur.
8. Une valeur invalide peut produire une pr?diction plausible et silencieusement fausse, plus dangereuse qu'un ?chec visible.
9. Code : validation, cl?, limitation et journalisation. D?ploiement : TLS, secrets inject?s, utilisateur conteneur, r?seau et supervision.
