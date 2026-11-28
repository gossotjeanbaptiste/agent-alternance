import sys
import lmagent


def commande_soi():
    """Commande qui relance LMAgent lui-même : l'exe (version installée) ou python lmagent.py (depuis le code :
    le lanceur de la racine du projet, chemin stable des tâches planifiées)."""
    if getattr(sys, "frozen", False):
        return [sys.executable]
    return [sys.executable, str(lmagent.RACINE / "lmagent.py")]
