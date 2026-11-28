"""Le fichier Excel du suivi : création, lignes, lecture / écriture d'une case, enregistrement sans risque."""
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from mails import DOMAINES_PERSO  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from tableau.mise_en_forme import mettre_en_forme  # noqa: F401  (lu par les fonctions du paquet)
from tableau.statuts import COLS  # noqa: F401  (lu par les fonctions du paquet)
from tableau.statuts import COLS_A_CONTACTER  # noqa: F401  (lu par les fonctions du paquet)
from tableau.statuts import ancien_statut  # noqa: F401  (lu par les fonctions du paquet)
from tableau.texte import cle_lieu  # noqa: F401  (lu par les fonctions du paquet)
from tableau.texte import norm  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tableau.classeur.nom
from .suivi import Suivi  # noqa: E402,F401
