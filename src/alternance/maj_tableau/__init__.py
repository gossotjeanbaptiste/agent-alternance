"""Met à jour le tableau de suivi en comparant avec Outlook (brouillons et mails envoyés),
puis te demande ce que tu as fait pour tout ce qu'il ne peut pas deviner.

    python src\\alternance\\maj_tableau               -> mise à jour avec questions
    python src\\alternance\\maj_tableau --voir        -> affiche seulement l'état, ne modifie rien

Pas besoin du modèle IA : c'est instantané. Ferme le tableau Excel avant de lancer.
Tape Entrée pour passer une question (rien n'est changé pour cette ligne).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # modules de la routine (src/alternance)
import commun  # noqa: E402
from commun import CFG, P  # noqa: E402
from jours import date_relance  # noqa: E402
from mails import adresses, joindre  # noqa: E402
from messagerie import nom_messagerie, ouvrir  # noqa: E402
from tableau import A_POSTULER, MAIL, Suivi, as_date, statut_par_canal  # noqa: E402


VOIR = False
A_SUPPRIMER = []

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par maj_tableau.nom
from .demander import demander  # noqa: E402,F401
from .demander_date import demander_date  # noqa: E402,F401
from .titre import titre  # noqa: E402,F401
from ._infos_ligne import _infos_ligne  # noqa: E402,F401
from ._brouillon_avec_adresse import _brouillon_avec_adresse  # noqa: E402,F401
from ._sans_adresse import _sans_adresse  # noqa: E402,F401
from ._relance_repondue import _relance_repondue  # noqa: E402,F401
from ._relance import _relance  # noqa: E402,F401
from ._reponse_a_lire import _reponse_a_lire  # noqa: E402,F401
from ._traiter_ligne import _traiter_ligne  # noqa: E402,F401
from .main import main  # noqa: E402,F401
from .appliquer_candidature import appliquer_candidature  # noqa: E402,F401
