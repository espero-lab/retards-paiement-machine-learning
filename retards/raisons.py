"""Dire pourquoi une facture est signalée, avec des mots."""
import numpy as np

from retards.variables import COLONNES

PHRASES = {
    "retard_moyen": "ses retards passés", "dernier_retard": "son dernier paiement", "nb_ouvertes": "ses factures encore ouvertes",
    "nb_payees": "le nombre de factures déjà payées", "anciennete_jours": "l'ancienneté du client", "log_montant": "le montant",
    "effectif": "la taille du client", "delai_paiement_jours": "le délai accordé", "mois_echeance": "la période de l'année",
    "secteur": "son métier", "type_client": "le type de client", "mode_paiement": "le mode de paiement", "pays": "le pays", "canal": "le canal de vente",
}


def raisons(modele, f, combien=3):
    """Pour chaque facture, ce qui fait le plus monter son risque (valeurs de SHAP calculées par LightGBM)."""
    parts = modele.predict(f[COLONNES], pred_contrib=True)[:, :-1]
    return [[PHRASES[COLONNES[i]] for i in np.argsort(-ligne)[:combien] if ligne[i] > 0] for ligne in parts]
