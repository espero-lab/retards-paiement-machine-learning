"""Entraîner et noter le modèle."""
from lightgbm import LGBMClassifier
from sklearn.metrics import roc_auc_score

from retards.variables import COLONNES

REGLAGES = {"n_estimators": 65, "learning_rate": 0.05, "num_leaves": 15}
SEUIL = 0.13
APPEL, EVITE = 12, 60  # euros


def entrainer(f, **reglages):
    modele = LGBMClassifier(verbose=-1, random_state=0, **{**REGLAGES, **reglages})
    return modele.fit(f[COLONNES], f["en_retard"])


def probabilites(modele, f):
    return modele.predict_proba(f[COLONNES])[:, 1]


def noter(modele, f):
    p, y = probabilites(modele, f), f["en_retard"].to_numpy()
    appel = p >= SEUIL
    trouves = (appel & (y == 1)).sum()
    notes = {
        "auc": roc_auc_score(y, p),
        "retards_trouves": trouves / y.sum(),
        "part_appelee": appel.mean(),
        "annonce": p.mean(),
        "reel": y.mean(),
        "gain_par_facture": (trouves * EVITE - appel.sum() * APPEL) / len(y),
    }
    return {nom: round(float(v), 3) for nom, v in notes.items()}
