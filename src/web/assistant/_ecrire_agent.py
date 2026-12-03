import commun
import emplacements
import json
import reglages
import assistant


def _ecrire_agent(modifs):
    c = assistant.config_agent()
    for chemin, v in modifs.items():
        reglages.ecrire_chemin(c, chemin, v)
    f = emplacements.config_agent()
    f.parent.mkdir(parents=True, exist_ok=True)
    emplacements.ecrire_d_un_coup(f, json.dumps(c, ensure_ascii=False, indent=2) + "\n")
    commun.agent.CONFIG.update(c)
