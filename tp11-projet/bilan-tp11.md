# TP11 ? Bilan et compte rendu

## Contrat
| Entr?e | Type | Limites | Sortie |
|---|---|---|---|
| montant | nombre | (0, 1 000 000] | fraude bool?en |
| anciennete | entier | 0?600 mois | probabilite 0?1 |
| freq_24h | entier | 0?500 | version_modele |
| nuit | entier | 0 ou 1 | id_requete |

## Comparaison Flask / Django
| Cas | Flask local | Django via API |
|---|---|---|
| Benali | pr?diction locale, attendu 0.8899 | API, r?ponse + historique |
| montant -5 | validation navigateur/serveur, message clair | formulaire refuse avant API |
| API arr?t?e | sans objet | message service indisponible |

## Questions du compte rendu
1. Le mod?le sait calculer une sortie pour toute ligne num?rique et ne conna?t pas les r?gles m?tier. Les bornes sont valid?es dans le formulaire Flask, le sch?ma Pydantic de l?API et le formulaire Django/mobile.
2. Flask embarque/charge une copie du mod?le, qui doit ?tre red?ploy?e avec le site. Django appelle le contrat central de l?API : mise ? jour du mod?le c?t? API sans republier le site, sous r?serve de compatibilit? du contrat.
3. models.py d?finit la table, forms.py valide l?entr?e, views.py orchestre la requ?te et l?historique, urls.py route, admin.py expose les enregistrements. La base garde les pr?dictions consultables ; le log API garde des m?tadonn?es techniques sans donn?es personnelles.
4. Le navigateur applique CORS entre origines ; serveur-?-serveur Django et app native ne sont pas soumis ? cette restriction navigateur. Pour le port 8090, ajouter `http://localhost:8090` ? ORIGINES_WEB puis red?marrer l?API.
5. Dans l??mulateur Android, localhost d?signe l??mulateur lui-m?me ; 10.0.2.2 pointe vers le poste h?te. Chrome sur le poste utilise localhost. Un t?l?phone r?el utilise l?IP LAN du poste.
6. Tester le service isole r?seau, cl?, d?lais et parsing avant l?interface. Sans timeout, l?interface peut rester bloqu?e ind?finiment.
7. ?tats : saisie initiale, chargement, succ?s, erreur. D?sactiver le bouton ?vite les doublons et rend l?attente visible.
8. Le contrat HTTP versionn? et l?URL stable s?parent clients et h?bergement ; le conteneur remplace le processus local sans modifier le JSON.
9. Une cl? embarqu?e dans un binaire mobile n?est jamais secr?te face ? un utilisateur d?termin?. Pour le public, authentifier l?utilisateur et garder les secrets c?t? serveur, avec jetons courts et limitation.
10. Publier l?API derri?re HTTPS avec certificats valides ; d?sactiver le HTTP clair dans Android et n?autoriser que les domaines de production.

## Plan de tests ? jouer localement
| # | Cas | Attendu | R?sultat / capture |
|---:|---|---|---|
| 1 | Benali | fraude, 0.8899, version, r?f?rence | ? relever |
| 2 | montant -5 | donn?es invalides | ? relever |
| 3 | cl? erron?e | application non autoris?e | ? relever |
| 4 | API arr?t?e | connexion indisponible | ? relever |
| 5 | API muette | timeout apr?s 8 s | ? relever |
| 6 | origine CORS absente | navigateur bloque | ? relever |
| 7 | Django montant -5 | refus local avant API | ? relever |
| 8 | t?l?phone hors r?seau | connexion indisponible | ? relever |

Les mesures, traces, captures d??cran et essais sur appareil/Docker n?ont pas ?t? ex?cut?s dans cette session ; ils doivent ?tre ajout?s par lancement local.
