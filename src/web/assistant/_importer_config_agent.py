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
    emplacements.config_agent().write_text(json.dumps(ancienne_cfg, ensure_ascii=False, indent=2) + "\n",
                                           encoding="utf-8")
    commun.agent.CONFIG.update(ancienne_cfg)
    return True
