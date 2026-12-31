# Les factures payées en retard

Un négociant en matériaux de construction vend à crédit, en France et en Belgique. À partir de ses factures (fictives), on explore les retards, on entraîne un premier modèle qui signale les factures à risque, et on regroupe les clients selon leurs habitudes.

## La question et le résultat

Le jour où une facture part, quel est le risque qu'elle soit payée avec plus de 30 jours de retard ?

- D'octobre à décembre 2026, sur des factures jamais vues : 0,89 d'AUC.
- Gain estimé : 3,21 euros par facture (12 euros l'appel, 60 euros par retard évité).

## Vérifier en deux commandes

`uv sync` puis `uv run pytest` : le modèle est entraîné, et son score contrôlé.

## Les limites

- Les données sont fictives.
- En mars 2027, le modèle annonçait 13 % de retards : il y en a eu 27 %. Il faut le surveiller.
- Une personne décide de chaque appel.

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

## Du notebook au modèle en service

| Fichier de `retards/` | Rôle |
|---|---|
| donnees.py, variables.py | Ce qu'on savait un jour donné, et les variables du modèle |
| modele.py, suivi.py | Entraîner, noter, garder chaque essai dans MLflow |
| publier.py, api.py, raisons.py | Livrer le modèle, répondre avec un score et ses raisons |
| surveiller.py, reentrainer.py | Mesurer la dérive, puis remplacer le modèle si le nouveau rapporte plus |
| lundi.py | La liste des factures à relancer |

La première fois, on entraîne un modèle et on le met en service, dans `uv run python` :

```python
from retards import publier, suivi
notes, version = suivi.essayer("2026-12-31")
suivi.mettre_en_service(version)
publier.publier(suivi.en_service(), "2026-12-31", version)
```

Chaque mois : `uv run python -m retards.reentrainer 2027-06-30`. Chaque lundi : `uv run python -m retards.lundi 2027-06-07`.
Le modèle en service : `docker build -t retards .` puis `docker run -p 8000:8000 retards`.
