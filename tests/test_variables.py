import pandas as pd

from retards.variables import ajouter_reponse, historique

J = pd.Timestamp


def facture(numero, faite, echeance, payee):
    return {"facture_id": numero, "client_id": "C1", "date_facture": J(faite), "date_echeance": J(echeance), "date_paiement": J(payee) if payee else pd.NaT}


def test_l_historique_suit_les_paiements_recus():
    f = pd.DataFrame([facture("A", "2026-01-01", "2026-01-31", "2026-02-10"), facture("B", "2026-01-05", "2026-02-04", "2026-02-04"), facture("C", "2026-03-01", "2026-03-31", None)])
    h = historique(f)
    assert h["nb_payees"].tolist() == [1, 2]
    assert h["retard_moyen"].tolist() == [0, 5]




def test_la_reponse_attend_trente_jours():
    f = pd.DataFrame([
        facture("A", "2026-01-01", "2026-01-31", None),
        facture("B", "2026-02-01", "2026-03-03", None),
    ])
    r = ajouter_reponse(f, "2026-03-15")
    assert r["facture_id"].tolist() == ["A"]
    assert r["en_retard"].tolist() == [1]
