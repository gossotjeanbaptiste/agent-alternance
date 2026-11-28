"""Quand l'utilisateur quitte LMAgent (icône près de l'horloge, bouton ⏻ de l'interface, Ctrl+C), il lui est demandé
s'il faut mettre la tour en veille (bouton ⏻ : dans la page ; icône ou Ctrl+C : fenêtre Windows oui / non) ; s'il
répond oui, LM Studio est fermé sur la tour puis elle est mise en veille. Réglage « tour.veille_en_quittant » coupé :
aucune question, la tour reste allumée. Jamais pour une fermeture due à
une mise à jour automatique (LMAgent se relance tout de suite), ni pendant une routine (elle continue et a besoin de
la tour), ni si la carte graphique de la tour est occupée (quelqu'un s'en sert), ni si la tour est déjà injoignable.
Chaque étape est notée dans ARRET : la page de fermeture l'affiche en direct (/api/arret)."""


ARRET = {"lignes": [], "fini": False}     # journal de la fermeture, lu par la page pendant qu'elle se fait

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par veille_tour.nom
from ._journal import _journal  # noqa: E402,F401
from .active import active  # noqa: E402,F401
from ._fermer_lmstudio import _fermer_lmstudio  # noqa: E402,F401
from .en_quittant import en_quittant  # noqa: E402,F401
from .demander import demander  # noqa: E402,F401
