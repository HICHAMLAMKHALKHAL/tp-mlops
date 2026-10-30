| Critere | Manuel TP3 | H2O AutoML | FLAML |
|---|---:|---:|---:|
| F1 jeu de test | 0.8669 | non execute | 0.8441 |
| Modele retenu | foret aleatoire 500 arbres, profondeur 16 | — | LightGBM |
| Latence mediane | 31.4 ms (port 8000) | non mesuree | 6.6 ms (port 8101) |
| Taille du fichier local | 7.77 MiB | non mesuree | 43.1 KiB |
| Dependances en production | Python | Python + Java + serveur H2O | Python |
| Explicabilite | moyenne | faible pour un ensemble | moyenne |

Mesures locales du 30/10/2026. La latence depend de la charge. La partie H2O reste a executer: le paquet H2O telecharge son serveur Java d'environ 280 Mo.
