"""Le nom d'une entreprise : ses mots distinctifs, un domaine qui lui ressemble, la ville de son adresse."""
import reglages
from sites.pages import _racine  # noqa: F401  (lu par les fonctions du paquet)


# modifiable dans la page Paramètres (section « Sites des entreprises »)
ANNUAIRES = tuple(reglages.valeur("sites.annuaires"))          # sites qui parlent de l'entreprise sans être le sien
FORMES = {"sarl", "sas", "sasu", "eurl", "sa", "sci", "snc", "groupe", "group", "france", "societe", "soc",
          "ste", "et", "de", "des", "du", "la", "le", "les", "services", "service", "informatique"}
JURIDIQUE = {"sarl", "sas", "sasu", "eurl", "sa", "sci", "snc", "soc", "ste", "societe", "et", "de", "des",
             "du", "la", "le", "les"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sites.noms.nom
from ._norm import _norm  # noqa: E402,F401
from ._mots_nom import _mots_nom  # noqa: E402,F401
from ._mots import _mots  # noqa: E402,F401
from .ressemble import ressemble  # noqa: E402,F401
from ._repere_lieu import _repere_lieu  # noqa: E402,F401
