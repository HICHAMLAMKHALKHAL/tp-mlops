# Comptes rendus TP MLOps 1 a 7

## TP1
1. Un parametre est un reglage d'entree fixe pour une execution (p. ex. `max_depth=12`); une metrique est un resultat mesure (p. ex. `f1_test=0.8669`).
2. Je choisis le modele le plus rapide si son F1 reste equivalent et satisfait le besoin metier; sinon je mesure le cout de latence de la meilleure qualite.
3. L'alias `production` est une reference mobile: on peut changer de version servie sans modifier le code du client.
4. Le pointeur DVC stocke le chemin, la taille et l'empreinte du contenu. Git suit ce petit manifeste; DVC garde les gros octets dans son cache/remote.
5. Journaliser aussi les versions Python/paquets, le commit, la graine, les donnees et leur empreinte rend l'execution rejouable.

## TP2
1. Le split doit etre unique et stable: refaire le decoupage a l'entrainement change les lignes vues et rend la comparaison/test incoherents.
2. Le run parent resume le pipeline; les enfants isolent chaque etape, ses erreurs, durees et artefacts.
3. Le seuil F1 se fixe avec le metier selon les couts FN/FP, contraintes de risque et donnees de validation independantes.
4. Des parametres differents non versionnes rendent les executions non comparables et empechent de reconstruire quel modele a ete produit.
5. L'entrainement est souvent le plus couteux; cache et reprise selective evitent de recalculer les etapes non affectees.
6. Un F1 different ne signifie pas necessairement un modele moins bon: un autre split change la difficulte et la composition de test; il faut comparer sur le meme test, ou repeter une evaluation robuste.

## TP3
1. `MLmodel` decrit les flavors/signature; `conda.yaml` et `requirements.txt` decrivent les dependances; `python_env.yaml` decrit l'environnement Python.
2. Une version est immuable et numerotee; un alias est un nom mobile (staging/production) qui permet au service de suivre une promotion ou un rollback sans redeploiement de code.
3. Pour expliquer une decision, consulter parametres, metriques, signature, artefacts, version du modele, donnees, commit et auteur/tags de l'execution.
4. Le commit et la version des donnees relient le resultat au code et aux exemples exacts qui l'ont produit.
5. La signature donne a l'equipe API les noms/types attendus et fait echouer clairement une requete mal formee.

## TP4
1. Git versionne bien le code mais devient lourd et lent avec des donnees binaires volumineuses; DVC garde le contenu a part et versionne des empreintes.
2. Le remote DVC contient les objets dont les empreintes sont referencees par les fichiers `.dvc`/`dvc.lock`.
3. Git revient au code/manifeste ancien; `dvc checkout` restaure les objets correspondants, donc code et donnees s'alignent.
4. `dvc.yaml` decrit commandes, dependances, parametres, sorties et metriques; DVC compare leurs empreintes et rejoue seulement les etapes affectees.
5. `dvc exp` garde les essais de parametres et metriques sans creer un commit Git a chaque essai.

## TP5
1. Avec 11.4% de fraudes, l'exactitude est trompeuse: toujours predire « legitime » atteint deja 88.6%. Le F1 mesure precision/rappel de la classe fraude. Le kNN profite d'une normalisation car le montant dominait les distances.
2. Sans graine, la variabilite aleatoire change le modele et les metriques; utiliser `random_state` dans scikit-learn/FLAML et une graine fixe dans KNIME.
3. Ici une fraude manquee coute souvent plus qu'une alerte a verifier; deplacer le seuil de decision permet de regler ce compromis selon le cout operationnel.
4. KNIME attend une cible categorielle pour classifier; Number to String la convertit. Dans Orange on declare `fraude` comme cible categorielle. Oublier conduit a une cible absente ou une tache de regression.
5. FLAML cherche des modeles/configurations et conserve ses essais; le composant KNIME automatise pretraitement, entrainement et comparaison avec une trace de workflow. Dans les deux cas, choix des donnees, cible, metrique, controle de fuite et validation restent a la charge de l'utilisateur.
6. Versionner `.ows`, `.knwf` et l'artefact avec Git/DVC. Orange/KNIME Analytics seuls ne fournissent pas un service de production administre; il faut un runtime/API, supervision et gestion des versions.
7. Le low-code sert les equipes metier et le prototypage visuel; le score inferieur sur un jeu ne retire pas l'interet d'accessibilite et de vitesse d'iteration.

## TP6
1. Un Stacked Ensemble combine plusieurs modeles via un meta-modele; il peut gagner en score mais expliquer un blocage exige d'examiner plusieurs contributions.
2. `max_models` borne le calcul, `seed` rend la recherche reproductible, et exclure Deep Learning evite une source de non-determinisme. Une duree fixe laisse le nombre d'essais dependre de la machine.
3. Le serveur H2O charge le modele en memoire; chaque requete passe par l'API Java. FLAML/scikit charge son artefact dans le processus Python, d'ou une latence potentiellement plus faible. Pour le temps reel, verifier latence, qualite et robustesse au niveau de service requis.
4. « Object not found » signifie que le modele H2O en memoire a disparu au redemarrage; health checks et requetes de sonde doivent declencher une alerte.
5. Le modele de production depend du compromis F1, latence, taille, dependances, explicabilite, reprise, cout d'exploitation et risque metier.
6. Conserver code, donnees DVC, graine, versions H2O/Java/Python, configuration AutoML, metriques et artefacts du modele.

## TP7
1. Prefect orchestre les traitements Python; Node-RED relie visuellement evenements et services; la CI execute les validations sur chaque changement du code.
2. L'equipe doit recevoir une alerte contenant l'etat, journaux, metriques, commit et identifiant d'execution. Node-RED peut surveiller l'API et consigner les incidents.
3. Les reprises ciblent les pannes transitoires de pipeline; une validation de qualite deterministe ne doit pas etre reessayee sans changement des donnees ou du modele.
4. Un bouton libre peut lancer trop d'entrainements ou pousser un modele invalide; ajouter authentification, droits, limites de frequence et validation avant promotion.
5. `otherwise` traitait une erreur HTTP comme une prediction normale: une surveillance doit distinguer et tester explicitement les etats succes, anomalie et panne.
6. L'interface facilite l'edition, mais les changements peuvent etre difficiles a relire; l'export JSON aide les diffs, sans versionner secrets, dependances externes ni etat d'execution.
7. Un nouveau lot de transactions, une derive de distribution ou une alerte qualite pourrait declencher le retrain; surveiller les donnees et emettre un evenement vers l'orchestrateur.
