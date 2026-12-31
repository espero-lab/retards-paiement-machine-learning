"""Les variables du modèle : seulement ce qu'on savait le jour de la facture."""
import numpy as np
import pandas as pd

NOMBRES = ["log_montant", "effectif", "delai_paiement_jours", "anciennete_jours", "nb_payees", "nb_ouvertes", "retard_moyen", "dernier_retard"]
CATEGORIES = {
    "pays": ["Belgique", "France"],
    "type_client": ["Artisan", "Collectivité", "Entreprise"],
    "secteur": ["Aménagement extérieur", "Collectivité publique", "Électricité", "Inconnu", "Maçonnerie", "Menuiserie",
                "Peinture et finitions", "Plomberie et chauffage", "Toiture"],
    "mode_paiement": ["Carte", "Chèque", "Prélèvement", "Virement"],
    "canal": ["Agence", "En ligne", "Téléphone"],
    "mois_echeance": list(range(1, 13)),
}
COLONNES = NOMBRES + list(CATEGORIES)
DELAI = pd.Timedelta(days=30)


def historique(factures):
    """Après chaque paiement reçu : ce qu'on sait des habitudes du client."""
    recus = factures.dropna(subset=["date_paiement"]).sort_values(["date_paiement", "facture_id"])
    attente = (recus["date_paiement"] - recus["date_echeance"]).dt.days
    par_client = attente.groupby(recus["client_id"])
    rang = par_client.cumcount() + 1
    return pd.DataFrame({"client_id": recus["client_id"], "vu_le": recus["date_paiement"], "nb_payees": rang,
                         "retard_moyen": par_client.cumsum() / rang, "dernier_retard": attente})


def calculer(clients, factures):
    """Une ligne par facture, avec toutes les colonnes du modèle."""
    f = factures.sort_values(["date_facture", "facture_id"]).reset_index(drop=True)
    f = pd.merge_asof(f, historique(f), left_on="date_facture", right_on="vu_le", by="client_id", allow_exact_matches=False)
    f["nb_payees"] = f["nb_payees"].fillna(0)
    f["nb_ouvertes"] = f.groupby("client_id").cumcount() - f["nb_payees"]
    f = f.merge(clients, on="client_id", validate="many_to_one")
    f["secteur"] = f["secteur"].fillna("Inconnu")
    f["anciennete_jours"] = (f["date_facture"] - f["date_entree"]).dt.days
    f["log_montant"] = np.log(f["montant_ht"])
    f["mois_echeance"] = f["date_echeance"].dt.month
    return typer(f)


def typer(f):
    """Les mêmes types partout : à l'entraînement comme dans l'API."""
    f = f.copy()
    for nom, valeurs in CATEGORIES.items():
        f[nom] = pd.Categorical(f[nom], categories=valeurs)
    return f.astype({n: float for n in NOMBRES})


def ajouter_reponse(f, au):
    """Garde les factures dont la réponse est connue le jour « au », et l'ajoute."""
    au = pd.Timestamp(au)
    f = f[f["date_echeance"] + DELAI < au].copy()
    f["en_retard"] = ((f["date_paiement"].fillna(au) - f["date_echeance"]) > DELAI).astype(int)
    return f
