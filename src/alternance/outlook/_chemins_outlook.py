from pathlib import Path
import reglages


def _chemins_outlook():
    """Emplacements possibles d'OUTLOOK.EXE (modifiables dans la page Paramètres, section « Messagerie »)."""
    return [Path(p) for p in reglages.valeur("outlook.chemins_exe")]
