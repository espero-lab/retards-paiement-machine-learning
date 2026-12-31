"""Une facture entre, une probabilité et ses raisons sortent."""
import json
from contextlib import asynccontextmanager
from datetime import date

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from retards.modele import probabilites
from retards.publier import SERVICE
from retards.raisons import raisons
from retards.variables import typer

etat = {}


@asynccontextmanager
async def demarrer(app):
    etat["modele"] = joblib.load(SERVICE / "modele.joblib")
    clients = pd.read_csv(SERVICE / "clients.csv", parse_dates=["date_entree"])
    etat["clients"] = clients.set_index("client_id")
    etat["fiche"] = json.loads((SERVICE / "fiche.json").read_text())
    yield


app = FastAPI(title="Retards de paiement", lifespan=demarrer)


class Facture(BaseModel):
    client_id: str
    date_facture: date
    montant_ht: float = Field(gt=0)
    canal: str = "Agence"


@app.get("/sante")
def sante():
    return etat["fiche"]


@app.post("/score")
def score(facture: Facture):
    if facture.client_id not in etat["clients"].index:
        raise HTTPException(404, "Client inconnu")
    client = etat["clients"].loc[facture.client_id]
    jour = pd.Timestamp(facture.date_facture)
    echeance = jour + pd.Timedelta(days=int(client["delai_paiement_jours"]))
    ligne = pd.DataFrame([{**client, "canal": facture.canal, "log_montant": np.log(facture.montant_ht),
        "mois_echeance": echeance.month, "anciennete_jours": (jour - client["date_entree"]).days}])
    ligne["secteur"] = ligne["secteur"].fillna("Inconnu")
    ligne = typer(ligne)
    p = float(probabilites(etat["modele"], ligne)[0])
    return {"probabilite": round(p, 2), "a_appeler": p >= etat["fiche"]["seuil"],
            "raisons": raisons(etat["modele"], ligne)[0]}
