"""Le modèle vieillit-il ?"""
import numpy as np
import pandas as pd

from retards.donnees import charger
from retards.modele import noter
from retards.suivi import preparer
from retards.variables import COLONNES, calculer


def parts(colonne, bornes=None):
    cases = colonne if bornes is None else pd.cut(colonne, bornes)
    return cases.value_counts(normalize=True, dropna=False).sort_index().clip(lower=0.001)


def ecart(avant, actuel):
    bornes = None
    if avant.dtype != "category":
        limites = avant.quantile(np.arange(0.1, 1, 0.1))
        bornes = np.unique(np.r_[-np.inf, limites, np.inf])
    a, b = parts(avant, bornes).align(parts(actuel, bornes), fill_value=0.001)
    return float(((b - a) * np.log(b / a)).sum())


def derive(mois):
    mois = pd.Period(mois, "M")
    f = calculer(*charger(mois.end_time.normalize()))
    periode = f["date_facture"].dt.to_period("M")
    actuel, avant = f[periode == mois], f[periode == mois - 12]
    indices = {c: ecart(avant[c], actuel[c]) for c in COLONNES}
    return pd.Series(indices).sort_values(ascending=False).round(3)


def performance(modele, au, depuis="2027-01"):
    f = preparer(au)
    f = f[f["date_facture"] >= depuis]
    lignes = {}
    for mois, g in f.groupby(f["date_facture"].dt.to_period("M")):
        if len(g) >= 300:
            lignes[str(mois)] = noter(modele, g)
    return pd.DataFrame(lignes).T
