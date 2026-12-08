"""Mails reçus pour une candidature : avis de non-remise (adresse invalide), réponses rattachées
(voir rapprochement.py) puis classées par le modèle."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
import re
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import DOMAINES_PERSO  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_adresse  # noqa: F401  (lu par les fonctions du paquet)
from rapprochement import correspond  # noqa: F401  (lu par les fonctions du paquet)
from tableau import DISPONIBILITES
from tableau import TRANSMISE
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)
from suivi import classement  # noqa: F401  (lu par les fonctions du paquet)


STATUT_DU_TYPE = {"entretien": "Entretien", "positive": "Réponse positive", "refus": "Refus", "transmise": TRANSMISE,
                  "disponibilites": DISPONIBILITES}

# adresses qui ne lisent pas les réponses (robots, filtres anti-spam qui demandent une confirmation) : jamais notées
# comme adresse de l'entreprise
ROBOTS = re.compile(r"no-?reply|ne-?pas-?repondre|do-?not-?reply|mailer-daemon|postmaster|notifications?@|"
                    r"mailinblack|mailsafe|antispam|anti-spam|vadesecure", re.I)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.reponses.nom
from .adresse_invalide import adresse_invalide  # noqa: E402,F401
from .noter_adresse import noter_adresse  # noqa: E402,F401
from ._rattachees import _rattachees  # noqa: E402,F401
from .reponses_recues import reponses_recues  # noqa: E402,F401
