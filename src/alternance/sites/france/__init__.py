"""Site d'une entreprise en France ? (réglage « sites.verifier_france », preuves dans pays.py)"""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sites.france.nom
from .verifier_france import verifier_france  # noqa: E402,F401
from .site_en_france import site_en_france  # noqa: E402,F401
