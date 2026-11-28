"""Bouton « 🎓 Postuler par La Bonne Alternance » des candidatures « adresse à trouver » de la page À postuler :
l'entreprise vient de La Bonne Alternance (lien de sa fiche), ou elle y est cherchée au clic (SIRET, sinon nom autour
de son adresse : lba_recherche.py). La lettre du brouillon est gardée pour le formulaire, la candidature repasse en
« À postuler (La Bonne Alternance) », le brouillon sans adresse va à la corbeille, puis le modèle écrit les réponses
aux questions du formulaire (et la lettre s'il n'y en avait pas)."""
import chemins  # noqa: F401  (rend les modules d'alternance importables)
from tableau import ADRESSE_A_TROUVER  # noqa: F401  (lu par les fonctions du paquet)
from tableau import LBA  # noqa: F401  (lu par les fonctions du paquet)
from tableau import Suivi  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par vers_lba.nom
from .fiche_lba import fiche_lba  # noqa: E402,F401
from .possible import possible  # noqa: E402,F401
from ._chercher_fiche import _chercher_fiche  # noqa: E402,F401
from ._lettre_du_brouillon import _lettre_du_brouillon  # noqa: E402,F401
from ._ligne_a_trouver import _ligne_a_trouver  # noqa: E402,F401
from .passer_par_lba import passer_par_lba  # noqa: E402,F401
