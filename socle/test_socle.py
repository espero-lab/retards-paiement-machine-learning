import pandas as pd
import pytest
from preparation import CATEGORIES, NOMBRES, niveau_de_risque, preparation


@pytest.mark.parametrize("probabilite, attendu", [(0, "faible"), (0.15, "moyen"), (0.39, "moyen"), (0.4, "élevé"), (1, "élevé")])
def test_niveau_de_risque(probabilite, attendu):
    assert niveau_de_risque(probabilite) == attendu


def test_probabilite_impossible():
    with pytest.raises(ValueError):
        niveau_de_risque(1.2)


def test_preparation_accepte_un_nouveau_client():
    ancien = pd.DataFrame({**{n: [1.0, 2.0] for n in NOMBRES}, **{c: ["a", "b"] for c in CATEGORIES}})
    nouveau = pd.DataFrame({**{n: [None] for n in NOMBRES}, **{c: ["jamais vu"] for c in CATEGORIES}}).astype({n: float for n in NOMBRES})
    prepare = preparation().fit(ancien)
    assert prepare.transform(nouveau).shape[1] == prepare.transform(ancien).shape[1]
