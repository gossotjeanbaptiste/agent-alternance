"""Thème de l'interface (réglage « interface.theme ») : clair, sombre, ou celui du système (par défaut).
La page reçoit data-theme="clair" / "sombre" sur <html> ; sans attribut, style.css suit le thème de Windows.
Formes de lumière du fond coupées (réglage « interface.formes_lumiere ») : data-lumieres="non" sur <html>."""

CHOIX = {"clair": "clair", "sombre": "sombre"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par theme.nom
from .attribut import attribut  # noqa: E402,F401
from .sans_lumieres import sans_lumieres  # noqa: E402,F401
