import commun
import emplacements
import json
import assistant


def _adapter_chemins(base, dest):
    """Chemins de l'ancienne installation (tableau, pièces jointes) -> nouveaux emplacements, dans
    config_alternance.json du dossier de données dest (et dans sa copie en mémoire)."""
    cfg = assistant._lire(dest / "config_alternance.json") or {}
    ancien = str(base.resolve()).lower()
    if str(commun.P(cfg.get("tableau_suivi") or "")).lower().startswith(ancien):
        cfg["tableau_suivi"] = ""          # = suivi_alternance.xlsx du nouveau dossier de données
    pj = []
    for p in cfg.get("pieces_jointes") or []:
        p_abs = commun.P(p)
        pj.append(str(emplacements.dossier("pieces_jointes") / p_abs.name)
                  if str(p_abs).lower().startswith(ancien) else p)
    cfg["pieces_jointes"] = pj
    (dest / "config_alternance.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    commun.CFG.clear()
    commun.CFG.update(cfg)
