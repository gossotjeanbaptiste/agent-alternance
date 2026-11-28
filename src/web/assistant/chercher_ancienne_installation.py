from pathlib import Path
import emplacements
import assistant


def chercher_ancienne_installation(chemin=None):
    """Dossier d'une installation existante (copie du projet lancée depuis le code), à importer."""
    candidats = [Path(chemin).expanduser()] if chemin else [Path.home() / "Documents" / "lm_agent"]
    soi = {emplacements.BASE.resolve()} | ({emplacements.SOURCE.resolve()} if emplacements.DEPUIS_LE_CODE else set())
    for base in candidats:
        if base.resolve() not in soi and assistant._config_dans(base):
            return base
    return None
