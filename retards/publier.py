"""Préparer le dossier livré avec l'API : le modèle, l'état des clients et une fiche."""
import json
from pathlib import Path

import joblib

from retards.donnees import charger
from retards.modele import SEUIL
from retards.variables import historique

SERVICE = Path(__file__).resolve().parents[1] / "service"


def etat_des_clients(au):
    """Ce qu'on sait de chaque client ce jour-là : une ligne par client."""
    clients, factures = charger(au)
    dernier = historique(factures).drop_duplicates("client_id", keep="last").set_index("client_id")
    etat = clients.set_index("client_id").join(dernier[["nb_payees", "retard_moyen", "dernier_retard"]])
    etat["nb_payees"] = etat["nb_payees"].fillna(0).astype(int)
    etat["nb_ouvertes"] = factures["client_id"].value_counts().reindex(etat.index, fill_value=0) - etat["nb_payees"]
    return etat.reset_index()


def publier(modele, au, version, dossier=SERVICE):
    dossier.mkdir(exist_ok=True)
    joblib.dump(modele, dossier / "modele.joblib")
    etat_des_clients(au).to_csv(dossier / "clients.csv", index=False)
    (dossier / "fiche.json").write_text(json.dumps({"version": str(version), "donnees_au": str(au), "seuil": SEUIL}), encoding="utf-8")
