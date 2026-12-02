"""Sites d'entreprise déjà fouillés : résultat de la recherche (site, adresse, formulaire) gardé quelques jours dans
donnees/sites_cherches.json, pour ne pas refouiller à chaque passage les entreprises gardées en réserve (sans
adresse) et jamais retenues. Durée : réglage la_bonne_alternance.jours_recherche_site (0 : rien n'est gardé).
Rien n'est écrit en mode essai ; fichier écrit à côté puis remplacé d'un seul coup."""
import commun  # noqa: F401  (lu par les fonctions du paquet)
import donnees  # noqa: F401  (lu par les fonctions du paquet)
from tableau import cle_lieu  # noqa: F401  (lu par les fonctions du paquet)
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)

NOM = "sites_cherches.json"
CHAMPS = ("site", "email", "formulaire")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sites_connus.nom
from .fichier import fichier  # noqa: E402,F401
from .cle import cle  # noqa: E402,F401
from .lire import lire  # noqa: E402,F401
from .recents import recents  # noqa: E402,F401
from .retrouver import retrouver  # noqa: E402,F401
from .noter import noter  # noqa: E402,F401
