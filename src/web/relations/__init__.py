"""Relations LinkedIn (export Connections.csv) qui travaillent dans une entreprise du tableau ; import de l'export
(Connections.csv ou l'archive .zip de LinkedIn) et ajout d'une relation à la main, fusionnés sans doublon."""
import emplacements
from chemins import ROOT  # noqa: F401
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)


FICHIER = emplacements.dossier("linkedin") / "Connections.csv"
COLONNES = ["First Name", "Last Name", "URL", "Email Address", "Company", "Position", "Connected On"]
TAILLE_MAX = 20 * 1024 * 1024      # export envoyé depuis la page (CSV, ou CSV dans l'archive) : 20 Mo au plus

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par relations.nom
from ._lire_texte import _lire_texte  # noqa: E402,F401
from .lire_relations import lire_relations  # noqa: E402,F401
from .correspondances import correspondances  # noqa: E402,F401
from ._cle import _cle  # noqa: E402,F401
from ._enregistrer import _enregistrer  # noqa: E402,F401
from ._fusionner import _fusionner  # noqa: E402,F401
from ._contenu_csv import _contenu_csv  # noqa: E402,F401
from .importer import importer  # noqa: E402,F401
from .ajouter import ajouter  # noqa: E402,F401
