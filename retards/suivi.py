"""Noter chaque entraînement dans MLflow."""
import mlflow
import pandas as pd
from mlflow import MlflowClient

from retards.donnees import charger
from retards.modele import REGLAGES, entrainer, noter
from retards.variables import DELAI, ajouter_reponse, calculer

NOM = "retards-paiement"
mlflow.set_tracking_uri("sqlite:///mlflow.db")


def preparer(au):
    clients, factures = charger(au)
    return ajouter_reponse(calculer(clients, factures), au)


def decouper(f, mois_de_test=3, mois_d_histoire=None):
    coupe = f["date_facture"].max() - pd.DateOffset(months=mois_de_test)
    recent, avant = f[f["date_facture"] > coupe], f[f["date_echeance"] + DELAI < coupe]
    if mois_d_histoire:
        avant = avant[avant["date_facture"] > coupe - pd.DateOffset(months=mois_d_histoire)]
    return avant, recent


def essayer(au, mois_d_histoire=None, **reglages):
    mlflow.set_experiment(NOM)
    apprentissage, recent = decouper(preparer(au), mois_d_histoire=mois_d_histoire)
    with mlflow.start_run(run_name=f"{au} {reglages or 'nos réglages'}"):
        mlflow.log_params({**REGLAGES, **reglages, "au": au, "factures": len(apprentissage)})
        modele = entrainer(apprentissage, **reglages)
        notes = noter(modele, recent)
        mlflow.log_metrics(notes)
        info = mlflow.lightgbm.log_model(modele, name="modele", registered_model_name=NOM)
    return notes, info.registered_model_version


def mettre_en_service(version):
    MlflowClient().set_registered_model_alias(NOM, "en-service", version)


def en_service():
    return mlflow.lightgbm.load_model(f"models:/{NOM}@en-service")
