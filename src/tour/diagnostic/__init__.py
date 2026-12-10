"""Pourquoi LM Studio ne démarre pas sur la tour (vérifications en lecture seule), et erreurs PowerShell lisibles."""
from tour import T  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tour.diagnostic.nom
from .erreur_powershell import erreur_powershell  # noqa: E402,F401
from .diagnostic_lmstudio import diagnostic_lmstudio  # noqa: E402,F401
from .lire_diagnostic import lire_diagnostic  # noqa: E402,F401
from .lire_etat_windows import lire_etat_windows  # noqa: E402,F401
from .etat_windows import etat_windows  # noqa: E402,F401
