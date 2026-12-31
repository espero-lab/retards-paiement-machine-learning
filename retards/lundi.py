"""La liste du lundi : qui relancer en priorité, et pourquoi."""
import sys

import pandas as pd

from retards.donnees import charger
from retards.modele import SEUIL, probabilites
from retards.raisons import raisons
from retards.suivi import en_service
from retards.variables import DELAI, calculer

au = pd.Timestamp(sys.argv[1])
f = calculer(*charger(au))
f = f[f["date_paiement"].isna() & (f["date_echeance"] + DELAI >= au)].copy()

modele = en_service()
f["probabilite"] = probabilites(modele, f).round(2)
f = f[f["probabilite"] >= SEUIL]

f["enjeu"] = (f["probabilite"] * f["montant_ttc"]).round()
f = f.nlargest(20, "enjeu")
f["raisons"] = [", ".join(r) for r in raisons(modele, f)]

colonnes = ["facture_id", "client_id", "montant_ttc", "probabilite", "enjeu", "raisons"]
f[colonnes].to_csv(f"a-relancer-{sys.argv[1]}.csv", index=False)
print(f[colonnes].head(8).to_string(index=False))
