"""La préparation commune à tous les modèles du projet."""
from sklearn.compose import make_column_transformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NOMBRES = ["log_montant", "effectif", "delai_paiement_jours", "anciennete_jours", "nb_payees", "nb_ouvertes", "retard_moyen", "dernier_retard"]
CATEGORIES = ["pays", "type_client", "secteur", "mode_paiement", "canal", "mois_echeance"]


def preparation():
    """Remplit les trous, met les nombres à la même échelle et encode les catégories."""
    nombres = make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler())
    return make_column_transformer(
        (nombres, NOMBRES),
        (OneHotEncoder(handle_unknown="ignore", sparse_output=False), CATEGORIES),
        verbose_feature_names_out=False,
    )
