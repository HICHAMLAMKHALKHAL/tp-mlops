# TP08 — Résultats et réponses

Les calculs Python sont dans `reports/tp08_metrics.json` (`src/xai_suite.py`); Orange Explain est reproduit dans `reports/orange_xai.json` (`src/orange_tp8.py`). Les figures PNG sont dans `reports/`.

## Synthèse des exercices
Mme Benali: forêt Python P=0,8899; SHAP exact en probabilité: nuit +0,3677, montant +0,3555, ancienneté +0,0798, fréquence −0,0284. L'exécution H2O archivée a produit un GBM, P=0,9679, avec des contributions en log-cotes (`reports/h2o_xai.txt`); EBM: P=0,9838. LIME est une approximation locale. Pour Orange 3.40 / Explain 0.6.11, les calculs réels de l'add-on donnent P=0,94, base=0,085, montant +0,401, nuit=0 +0,206, nuit=1 +0,203, ancienneté +0,066, fréquence −0,021. Importance permutation AUC: nuit 0,137 > montant 0,134 > fréquence 0,132 > ancienneté 0,127. Les résultats détaillés sont dans `reports/orange_xai.json`.

| Outil | P(fraude) Benali | Causes principales | Format / fidélité | Code |
|---|---:|---|---|---|
| Forêt + SHAP (Python) | 0,890 | nuit +0,368; montant +0,355 | probabilité, TreeSHAP exact | élevé |
| Forêt + LIME (Python) | 0,890 | montant ~+0,45; nuit ~+0,21 | règles locales, approximation dépendante du voisinage | élevé |
| EBM (InterpretML) | 0,984 | montant, nuit | modèle additif interprétable; contributions en log-cotes | élevé |
| Orange Explain | 0,940 (mesuré) | montant +0,401; nuit ~+0,409 | SHAP en probabilité; nuit répartie en modalités | aucun |
| H2O GBM (sortie archivée) | 0,968 | montant +4,407; nuit +3,648 | log-cotes, contributions H2O | moyen |

## Réponses
1. Message client: « Votre paiement a été mis en vérification car son montant et son horaire nocturne ressemblent davantage à des opérations frauduleuses; un paiement effectué de jour aurait un risque estimé plus faible. » Contrefactuel actionnable: même opération de jour, P=0,098 au lieu de 0,890. Baisser à 530 MAD donne P=0,415 mais change la transaction; exiger 92 mois d'ancienneté est irréaliste et non actionnable.
2. MDI, permutation et SHAP diffèrent: MDI répartit les gains de séparation internes; permutation mesure la perte du score quand une variable est brouillée; SHAP mesure les contributions moyennes. Nuit a MDI 0,093 mais permutation F1 0,193 dans les mesures de la forêt Python. Pour Orange, l'AUC perdue mesurée vaut 0,137 pour nuit, 0,134 montant, 0,132 fréquence et 0,127 ancienneté. SHAP global agrégé donne montant 0,114, nuit 0,071, ancienneté 0,057, fréquence 0,054. Ces classements diffèrent du point de contrôle du sujet, car le modèle et l'échantillonnage sont différents.
3. LIME: montant et nuit gardent un effet positif dans les dix tirages. À 500 voisins, ancienneté change de signe (−0,007 à +0,060), tandis que fréquence reste négative; à 2 000 voisins, fréquence change de signe (−0,037 à +0,012). Répéter plusieurs graines et tailles, puis ne communiquer que les facteurs robustes, avec SHAP comme contrôle.
4. La fuite est la colonne `statut_enquete`, disponible après la décision: importance permutation dominante et F1=0,9323, artificiellement élevé. Le modèle apprend le résultat de l'enquête et échoue au moment réel d'inférence.
5. Logistique avec log(montant): F1=0,8593 contre 0,8636 pour la forêt. Pour bloquer un paiement, aucun modèle ne devrait agir seul; la logistique est plus simple à auditer pour une recommandation de revue, avec seuil validé et recours humain.
6. Le groupe fictif B contient davantage de clients récents; ancienneté agit comme proxy. FPR B=2,13 % vs A=1,08 %, rappel proche (85,51 % vs 84,62 %). Suivre FPR pour le coût des fausses alertes et le rappel pour les fraudes manquées, avec intervalles de confiance et groupes réels légalement définis.
7. Comparer d'abord la même population, le même résultat cible et des unités cohérentes. SHAP forêt est ici en probabilité, H2O en log-cotes; les valeurs additives ne sont pas directement comparables. La somme H2O (biais inclus) donne le logit, puis la fonction logistique donne P≈0,968. Orange traite nuit comme deux modalités et répartit son effet (+0,206 et +0,203).
8. Le garde-fou de concentration repère aussi une variable renommée si elle domine. Part = importance positive max / somme des importances positives; seuil prévu 60 %. Il faut compléter le contrôle par audit de provenance et corrélations: la concentration seule ne prouve pas une fuite.
9. Pour reconstituer la décision: identifiant/version du modèle, version dataset et split, code et graine, caractéristiques d'entrée, score, seuil et décision, explication SHAP, groupe de surveillance, horodatage, run MLflow et revue humaine.

## Valeurs effectivement mesurées
F1 fuite 0,9323; logistique log-montant 0,8593; EBM 0,8538; boosting monotone 0,8527 vs 0,8390 libre; substitut accord global 92,08 % et accord sur fraudes 56,92 % (profondeur 3). Les résultats complets et groupes sont dans `tp08_metrics.json`.

## Livrables Orange
`workflows/explication-tp8.ows` contient 8 widgets et 11 liens. La configuration locale `src/orange_tp8_config.py` permet de l'ouvrir dans Orange sur ce poste. Capture du canevas: `reports/orange_workflow.png`. `reports/orange_xai.json` contient l'execution reproductible par les fonctions d'Orange Explain 0.6.11; `reports/orange_prediction.png` visualise ces contributions calculees. Le CSV client est `data/benali.csv`; `data/benali_orange.tab` fixe types et role des colonnes pour Orange.
