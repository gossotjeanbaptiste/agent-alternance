"""Mise en forme du tableau à l'enregistrement : en-tête, largeurs, dates, couleur des statuts, filtres,
liste déroulante des statuts (lue dans une feuille cachée « Statuts »)."""
from tableau.statuts import STATUTS  # noqa: F401  (lu par les fonctions du paquet)

LARGEURS = {"Entreprise": 28, "Poste": 30, "Lieu": 18, "Lien": 30, "Contact": 22, "Email": 34,
            "Statut": 26, "Dernière réponse": 50, "Notes": 50}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tableau.mise_en_forme.nom
from .mettre_en_forme import mettre_en_forme  # noqa: E402,F401
from ._liste_des_statuts import _liste_des_statuts  # noqa: E402,F401
