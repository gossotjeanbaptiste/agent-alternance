import commun
import emplacements
import json
import assistant


def _importer_config_agent(perso):
    """Reprend config.json de l'ancienne installation (assistant marqué fait). Vrai s'il a été repris."""
    ancienne_cfg = assistant._lire(perso / "config.json")
    if ancienne_cfg is None:
        return False
    ancienne_cfg["assistant_a_faire"] = False
    emplacements.config_agent().parent.mkdir(parents=True, exist_ok=True)
    emplacements.ecrire_d_un_coup(emplacements.config_agent(), json.dumps(ancienne_cfg, ensure_ascii=False, indent=2) + "\n")
    commun.agent.CONFIG.update(ancienne_cfg)
    return True
