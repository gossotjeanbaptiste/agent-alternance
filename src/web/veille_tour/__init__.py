"""Quand l'utilisateur quitte LMAgent (icône près de l'horloge, bouton ⏻ de l'interface, Ctrl+C) et que la tour est
allumée (SSH qui répond, vérifié en DELAI_JOIGNABLE au plus), il lui est demandé « La tour est allumée : que faire ? » :
mettre en veille, éteindre ou laisser allumée (bouton ⏻ : dans la page ; icône ou Ctrl+C : fenêtre Windows
Oui / Non / Annuler). Une mise à jour de Windows qui attend un redémarrage est signalée (elle s'installerait à
l'extinction). Veille ou extinction : LM Studio est fermé sur la tour d'abord ; extinction dans DELAI_EXTINCTION s
(LMAgent ne sera plus là pour l'annuler). Tour éteinte ou en veille, réglage « tour.veille_en_quittant » coupé :
aucune question. Jamais pour une fermeture due à une mise à jour automatique (LMAgent se relance tout de suite), ni
pendant une routine (elle continue et a besoin de la tour), ni si la carte graphique de la tour est occupée (quelqu'un
s'en sert), ni si la tour est déjà injoignable.
Chaque étape est notée dans ARRET : la page de fermeture l'affiche en direct (/api/arret)."""


ARRET = {"lignes": [], "fini": False}     # journal de la fermeture, lu par la page pendant qu'elle se fait
DELAI_JOIGNABLE = 1.4      # s : la tour est-elle allumée ? (Tailscale et réseau local en même temps)
DELAI_EXTINCTION = 10      # s avant l'arrêt de la tour quand on quitte
CHOIX = ("veille", "eteindre")
AIDE_EXTINCTION = ("Éteinte, la tour mettra environ une minute à redémarrer la prochaine fois, contre ~15 s depuis la "
                   "veille.")
MAJ_EN_ATTENTE = ("Une mise à jour de Windows attend sur la tour : elle s'installera à l'arrêt et il faudra rouvrir ta "
                  "session sur la tour avant que LMAgent puisse s'en servir. La veille l'évite.")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par veille_tour.nom
from ._journal import _journal  # noqa: E402,F401
from .active import active  # noqa: E402,F401
from .allumee import allumee  # noqa: E402,F401
from .a_proposer import a_proposer  # noqa: E402,F401
from .mise_a_jour_en_attente import mise_a_jour_en_attente  # noqa: E402,F401
from ._fermer_lmstudio import _fermer_lmstudio  # noqa: E402,F401
from .en_quittant import en_quittant  # noqa: E402,F401
from .demander import demander  # noqa: E402,F401
