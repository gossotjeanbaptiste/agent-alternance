"""
Routine quotidienne de recherche d'alternance.

    python src\\alternance\\alternance              -> suivi + relances, puis nouvelles candidatures
    python src\\alternance\\alternance --relances   -> seulement suivi + relances   (= relances.py)
    python src\\alternance\\alternance --recherche  -> seulement nouvelles candidatures (= recherche.py)
    python lmagent.py --routine mails             -> seulement les mails reçus (réponses, non-remises, envois)
    ajouter --essai pour tout simuler sans rien écrire

Organisation du code (modules internes dans src/alternance/) :
    commun.py        réglages partagés (config, profil, mode essai)
    jours.py         jours ouvrables, fériés, heures d'envoi
    modele.py        appels au modèle IA
    mails.py         outils sur les adresses / le texte
    tableau/         tableau de suivi Excel
    messagerie.py    choix de la messagerie : outlook.py (Outlook classique) ou imap/ (Gmail…)
    suivi/           mise à jour du suivi + relances
    sources.py       sources d'entreprises (liste perso, LinkedIn, La Bonne Alternance)
    candidatures.py  nouvelles candidatures
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # modules de la routine (src/alternance)
import commun  # noqa: E402
import reglages  # noqa: E402
from candidatures import nouvelles_candidatures  # noqa: E402
from commun import CFG, P, agent, say  # noqa: E402
from messagerie import MessagerieSurveillee, nom_messagerie, ouvrir  # noqa: E402
from suivi import mettre_a_jour  # noqa: E402
from tableau import Suivi  # noqa: E402


# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par alternance.nom
from ._arguments import _arguments  # noqa: E402,F401
from ._outlook_bloque import _outlook_bloque  # noqa: E402,F401
from ._armer_garde import _armer_garde  # noqa: E402,F401
from ._travailler import _travailler  # noqa: E402,F401
from .main import main  # noqa: E402,F401
