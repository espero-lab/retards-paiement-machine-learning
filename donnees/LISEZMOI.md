# Les données du projet

Un négociant en matériaux de construction vend à crédit à des artisans, des entreprises et des collectivités, en France et en Belgique. Ces données sont **entièrement fictives** : aucun client réel.

Fichiers CSV en UTF-8, séparateur virgule, point décimal, dates au format année-mois-jour. Données extraites le 31 décembre 2026. Comme dans une vraie entreprise, elles contiennent des erreurs de saisie : les trouver fait partie du travail.

## clients.csv : une ligne par client

| Colonne | Signification |
|---|---|
| client_id | Identifiant du client |
| pays, region | Où se trouve le client |
| type_client | Artisan, Entreprise ou Collectivité |
| secteur | Métier du client |
| effectif | Nombre de personnes |
| date_entree | Date d'ouverture du compte |
| mode_paiement | Virement, Prélèvement, Chèque ou Carte |
| delai_paiement_jours | Délai accordé, en jours après la date de facture |

## factures.csv : une ligne par facture

| Colonne | Signification |
|---|---|
| facture_id | Numéro de la facture |
| client_id | Le client facturé |
| date_facture, date_echeance | Date d'émission, et date limite de paiement |
| montant_ht, montant_ttc | Montants en euros, hors taxes et toutes taxes comprises |
| canal | Agence, Téléphone ou En ligne |
| date_paiement | Date du paiement ; vide si la facture n'était pas payée le jour de l'extraction |
| nb_relances | Nombre de relances envoyées après l'échéance, au jour de l'extraction |
