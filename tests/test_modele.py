"""Un modèle entraîné comme en vrai doit garder un score minimum, et l'API doit répondre comme lui."""
import numpy as np
import pytest
from fastapi.testclient import TestClient

from retards import api, publier
from retards.donnees import charger
from retards.modele import entrainer, noter, probabilites
from retards.suivi import decouper, preparer
from retards.variables import calculer

AU = "2026-12-31"


@pytest.fixture(scope="module")
def essai():
    apprentissage, recent = decouper(preparer(AU))
    return entrainer(apprentissage), recent


def test_score_minimum(essai):
    assert noter(*essai)["auc"] > 0.85


def test_l_api_repond_comme_le_modele(essai, tmp_path, monkeypatch):
    modele, _ = essai
    publier.publier(modele, AU, 0, tmp_path / "service")
    monkeypatch.setattr(api, "SERVICE", tmp_path / "service")
    f = calculer(*charger("2027-01-01"))
    f = f[f["date_facture"] == "2027-01-01"]
    attendu = probabilites(modele, f)
    with TestClient(api.app) as c:
        recu = [c.post("/score", json={"client_id": x.client_id, "date_facture": "2027-01-01", "montant_ht": x.montant_ht, "canal": x.canal}).json()["probabilite"] for x in f.itertuples()]
    assert len(recu) > 3
    assert np.allclose(recu, attendu, atol=0.006)
