"""Réglages et outils partagés par tous les modules de la routine d'alternance."""
import json
import sys
from pathlib import Path
SRC = Path(__file__).resolve().parents[2]    # dossier src/ (ce fichier est dans src/alternance/commun/)
sys.path.insert(0, str(SRC))                    # modules de la racine de src/ (agent, emplacements…)
import agent  # noqa: E402,F401  (connexion LM Studio, journal)
import donnees  # noqa: E402  (données personnelles : alternance/donnees/ ou %APPDATA%\LMAgent\donnees)


donnees.emplacements.ranger_au_demarrage()  # lancé depuis le code : racine du projet -> perso/
donnees.ranger()  # anciens emplacements (directement dans alternance/) -> alternance/donnees/
donnees.initialiser()  # installation neuve : config, profil et contre-prompt créés depuis les modèles
DONNEES = donnees.DONNEES
CFG = json.loads(donnees.chemin("config_alternance.json").read_text(encoding="utf-8"))
PROFIL = donnees.chemin("profil.md").read_text(encoding="utf-8")
INTERDITS = donnees.chemin("interdits.md")   # « contre-prompt » : ce que tu ne veux pas dans tes mails (facultatif)
# Le modèle citait les projets du profil par leur nom (« mon projet Xxx ») : le recruteur ne les connaît pas.
# Règle ajoutée à toutes les consignes de lettre, de réponses et de relance (avant le contre-prompt).
PROJETS_SANS_NOM = (
    "RÈGLE SUR MES PROJETS : ne cite JAMAIS le nom d'un de mes projets (personnels ou d'école), ni son lien, ni le "
    "nom de l'exercice d'école : le lecteur ne les connaît pas, un nom ne lui apprend rien. Décris le projet en une "
    "phrase courte, avec ce qu'il fait et la technologie utilisée (par exemple « un jeu de labyrinthe généré "
    "automatiquement, développé en Python à trois »).\n")
DEPUIS = None   # date : ne lire les mails envoyés et reçus qu'à partir de ce jour (--depuis) ; None = fenêtre habituelle
ESSAI = False   # True avec --essai : rien n'est écrit (ni brouillon, ni Excel)
GARDE = None    # minuteur qui arrête tout si la lecture d'Outlook se bloque


_PJ_SIGNALEES = set()

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par commun.nom
from .interdits import interdits  # noqa: E402,F401
from .P import P  # noqa: E402,F401
from .chemin_tableau import chemin_tableau  # noqa: E402,F401
from .pieces_jointes import pieces_jointes  # noqa: E402,F401
from .say import say  # noqa: E402,F401
from .etape import etape  # noqa: E402,F401
from .lire_signature_html import lire_signature_html  # noqa: E402,F401
from .signature_mail import signature_mail  # noqa: E402,F401
