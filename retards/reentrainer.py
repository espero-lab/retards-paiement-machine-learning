"""Chaque mois : un modèle neuf, comparé à celui en service."""
import sys

from retards import publier, suivi
from retards.modele import noter

MARGE = 0.10  # euro par facture


def reentrainer(au):
    _, recent = suivi.decouper(suivi.preparer(au))
    actuel = noter(suivi.en_service(), recent)["gain_par_facture"]
    notes, version = suivi.essayer(au, mois_d_histoire=8)
    nouveau = notes["gain_par_facture"]
    if nouveau > actuel + MARGE:
        suivi.mettre_en_service(version)
        publier.publier(suivi.en_service(), au, version)
        decision = f"version {version} mise en service"
    else:
        decision = "on garde l'ancien"
    print(f"{au} : en service {actuel:.2f} euros, nouveau {nouveau:.2f} euros, {decision}")


reentrainer(sys.argv[1])
