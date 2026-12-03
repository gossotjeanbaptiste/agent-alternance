import emplacements
from pathlib import Path
import json
import os
import donnees as donnees_paquet


def _corriger_chemin_tableau(alternance=None, donnees=None):
    """Le tableau est indiqué par un chemin complet dans la config : on le fait suivre s'il a été déplacé."""
    alternance, donnees = alternance or donnees_paquet.ALTERNANCE, donnees or donnees_paquet.DONNEES
    config = donnees / "config_alternance.json"
    if not config.exists():
        return
    try:
        cfg = json.loads(config.read_text(encoding="utf-8"))
    except Exception:
        return
    chemin_tableau = cfg.get("tableau_suivi") or ""
    reel = Path(os.path.expanduser(chemin_tableau)) if chemin_tableau else None
    if not reel or reel.exists() or reel.parent.resolve() != alternance.resolve():
        return
    deplace = donnees / reel.name
    if deplace.exists():
        cfg["tableau_suivi"] = chemin_tableau.replace(reel.name, "donnees/" + reel.name) \
            if chemin_tableau.endswith(reel.name) else str(deplace)
        emplacements.ecrire_d_un_coup(config, json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
        print("   📁 Chemin du tableau mis à jour dans la config (alternance/donnees/)")
