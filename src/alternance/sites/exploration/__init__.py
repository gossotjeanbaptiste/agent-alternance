"""Sur le site d'une entreprise : pages de contact, adresses mail affichées (même masquées), formulaire de contact."""
import reglages
from mails import DOMAINES_PERSO
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from sites.noms import _norm  # noqa: F401  (lu par les fonctions du paquet)
from sites.pages import _racine  # noqa: F401  (lu par les fonctions du paquet)


# modifiables dans la page Paramètres (section « Sites des entreprises »)
GRAND_PUBLIC = tuple(DOMAINES_PERSO)                             # messageries grand public (acceptées sur le site même)
MOTS_CONTACT = tuple(reglages.valeur("sites.mots_contact"))
PAGES_CLASSIQUES = tuple(reglages.valeur("sites.pages_classiques"))
PREFERES = ("recrutement", "rh", "jobs", "carriere", "contact")   # adresses préférées, dans l'ordre

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sites.exploration.nom
from ._cloudflare import _cloudflare  # noqa: E402,F401
from ._adresses import _adresses  # noqa: E402,F401
from ._a_un_formulaire import _a_un_formulaire  # noqa: E402,F401
from ._liens_contact import _liens_contact  # noqa: E402,F401
from ._parcourir import _parcourir  # noqa: E402,F401
from .explorer_site import explorer_site  # noqa: E402,F401
