"""Rapport : ce que les journaux du jour (logs/AAAA-MM-JJ.log) disent de l'activité sur une période.

Chaque routine commence par « ===== ROUTINE ALTERNANCE (…) ===== » ; une routine lancée en essai
(« essai » dans l'en-tête, ou lignes « [essai] ») n'est pas comptée : elle n'a rien écrit.
"""
import re
from chemins import LOGS  # noqa: F401  (lu par les fonctions du paquet)


HEURE = re.compile(r"^\[\d\d:\d\d:\d\d\]\s?")
FICHIER = re.compile(r"^(\d{4})-(\d\d)-(\d\d)\.log$")
TERMINEE = re.compile(r"✅ Routine(?: « ([^»]+) »)? terminée en (\d+) min")
TYPE_REPONSE = re.compile(r"📩 .*?: réponse \[([^\]]+)\]")
MACHINE = re.compile(r"🧠 Modèle utilisé : ([^(]+)")
NB_PROBLEMES = 12

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.journal.nom
from .fichiers import fichiers  # noqa: E402,F401
from .sections import sections  # noqa: E402,F401
from .est_essai import est_essai  # noqa: E402,F401
from .vide import vide  # noqa: E402,F401
from .compter_ligne import compter_ligne  # noqa: E402,F401
from .resumer import resumer  # noqa: E402,F401
