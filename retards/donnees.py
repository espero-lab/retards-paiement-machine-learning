"""Charger ce que l'entreprise savait à une date donnée."""
from pathlib import Path

import pandas as pd

DOSSIER = Path(__file__).resolve().parents[1] / "donnees"


def lire(nom, *dates):
    return pd.read_csv(DOSSIER / nom, parse_dates=list(dates))


def charger(au):
    """Clients et factures connus le jour « au » : les paiements arrivés après sont cachés."""
    au = pd.Timestamp(au)
    clients = pd.concat([lire("clients_propres.csv", "date_entree"), lire("2027/nouveaux_clients.csv", "date_entree")], ignore_index=True)
    factures = pd.concat([
        lire("factures_propres.csv", "date_facture", "date_echeance", "date_paiement"),
        lire("2027/factures_2027.csv", "date_facture", "date_echeance"),
    ], ignore_index=True)
    recents = lire("2027/paiements_2027.csv", "date_paiement").set_index("facture_id")["date_paiement"]
    factures["date_paiement"] = factures["date_paiement"].fillna(factures["facture_id"].map(recents))
    factures = factures[factures["date_facture"] <= au].copy()
    factures["date_paiement"] = factures["date_paiement"].where(factures["date_paiement"] <= au)
    return clients, factures
