# Fiche modèle — Détection de fraude (TP08)

## Usage prévu
Classer les transactions pour prioriser une vérification humaine. Un score élevé déclenche une revue, jamais un refus définitif automatique.

## Données et évaluation
5 000 transactions synthétiques, cible fraude, split stratifié implicite du sujet (75/25, graine 42). Forêt du TP3, F1 test 0,8636; précision 0,8769; rappel 0,8507.

## Explicabilité locale
Mme Benali (1 800 MAD, 30 mois, fréquence 4, nuit): P(fraude)=0,8899. SHAP exact: base 0,1153; nuit +0,3677; montant +0,3555; ancienneté +0,0798; fréquence −0,0284. La somme reconstitue 0,8899.

## Équité
Groupes A/B fictifs construits à partir de l'ancienneté (ils ne sont pas des attributs sensibles observés). FPR: A 1,08 %, B 2,13 %; rappel: A 84,62 %, B 85,51 %. Ce diagnostic synthétique signale une disparité, pas une mesure de discrimination réelle.

## Limites et précautions
Données synthétiques; aucune validation en production. Les explications décrivent le modèle, pas une causalité. LIME est local et varie avec l'échantillonnage; ne communiquer que les facteurs stables. Le contrefactuel « faire le paiement de jour » est actionnable mais ne garantit pas une décision réelle. L'ancienneté et les groupes proxy peuvent refléter des biais. Surveiller dérive, FPR/rappel par groupe, calibration et latence. Conserver version des données, code, modèle, graine, métriques et explications dans MLflow.

## Décision de mise en production
Préférer une file de revue humaine avec seuil calibré, tests d'équité et recours client. La logistique log(montant) obtient F1 0,8593 (écart −0,0043) et se justifie mieux; elle est préférable si son auditabilité compense cette faible perte. La forêt reste candidate si le rappel mesuré et la validation métier priment.

Revue: à approuver par responsable risque et conformité avant usage réel; prochaine revue dans 6 mois.
