import commun
import json
import reglages
import assistant


def _ecrire_alternance(modifs):
    f = commun.donnees.chemin("config_alternance.json")
    c = assistant._lire(f) or {}
    for chemin, v in modifs.items():
        reglages.ecrire_chemin(c, chemin, v)
    f.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    commun.CFG.clear()
    commun.CFG.update(c)
