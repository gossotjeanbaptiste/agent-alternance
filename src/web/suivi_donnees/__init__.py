"""Lecture du tableau de suivi, ajout et modification d'une ligne (chiffres du tableau de bord : statistiques.py)."""
import chemins  # noqa: F401  (rend les modules d'alternance importables)
import routines  # noqa: F401  (lu par les fonctions du paquet)
from tableau import Suivi  # noqa: F401  (lu par les fonctions du paquet)
from tableau import as_date  # noqa: F401  (lu par les fonctions du paquet)


REPONDU = {"Réponse positive", "Demande de disponibilités", "Entretien", "Accepté", "Refus", "Réponse à lire", "Candidature transmise"}
EN_ATTENTE = {"Candidaté (mail)", "Relancé", "Relance en brouillon", "Relance programmée",
              "Candidaté (La Bonne Alternance)", "Candidaté (formulaire du site)", "Candidaté (LinkedIn)",
              "Candidaté (autre canal)"}
COLONNES_DATES = ("Date ajout", "Date envoi", "Dernière action", "Relance prévue")


CHAMPS_AJOUT = ("Entreprise", "Poste", "Lieu", "Contact", "Email", "Téléphone", "Lien", "Source", "Notes")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi_donnees.nom
from .lire import lire  # noqa: E402,F401
from ._valider_ajout import _valider_ajout  # noqa: E402,F401
from ._nouvelle_ligne import _nouvelle_ligne  # noqa: E402,F401
from .ajouter import ajouter  # noqa: E402,F401
from .modifier import modifier  # noqa: E402,F401
