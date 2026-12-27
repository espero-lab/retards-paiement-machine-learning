# Les factures payées en retard

Un négociant en matériaux de construction vend à crédit, en France et en Belgique. À partir de ses factures (fictives), on explore les retards, on entraîne un premier modèle qui signale les factures à risque, et on regroupe les clients selon leurs habitudes.

## Lancer le projet

1. Installer [uv](https://docs.astral.sh/uv/), puis dans ce dossier : `uv sync`
2. Ouvrir le dossier dans VS Code et choisir l'environnement `.venv` comme noyau des notebooks.
3. Exécuter les notebooks de `socle/` dans l'ordre : chacun prépare les fichiers du suivant.

| Notebook | Contenu | Étiquette Git |
|---|---|---|
| 01-python-et-pandas | Charger, filtrer, regrouper, joindre | `socle-pandas` |
| 02-exploration | Nettoyer, explorer, résumer | `socle-exploration` |
| 03-preparation | Cible, fuite de données, variables, pipeline | `socle-preparation` |
| 04-premiers-modeles | Modèle naïf, régressions, régularisation | `socle-modeles` |
| 05-evaluation | Mesures, seuil, probabilités | `socle-evaluation` |
| 06-segmentation | Groupes de clients | `socle-segmentation` |

Les tests : `uv run pytest`. Les factures de 2026 forment le jeu de test : le socle ne les ouvre pas.
