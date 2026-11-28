"""Rapport : ce que le tableau de suivi dit des candidatures sur une période."""
from suivi_donnees import EN_ATTENTE  # noqa: F401  (lu par les fonctions du paquet)
from suivi_donnees import REPONDU  # noqa: F401  (lu par les fonctions du paquet)
from tableau import PAGE_A_POSTULER  # noqa: F401  (lu par les fonctions du paquet)


ENTRETIENS = {"Entretien", "Demande de disponibilités", "Accepté", "Réponse positive"}
JOURS_RELANCES = 14

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.bilan.nom
from .dans import dans  # noqa: E402,F401
from .canal import canal  # noqa: E402,F401
from .relances_a_venir import relances_a_venir  # noqa: E402,F401
from .tout_le_tableau import tout_le_tableau  # noqa: E402,F401
from .resumer import resumer  # noqa: E402,F401
