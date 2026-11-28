import emplacements
import json


def active():
    """Réglage lu dans config.json au moment de quitter (il a pu changer depuis le lancement)."""
    try:
        c = json.loads(emplacements.config_agent().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        c = {}
    import agent
    return agent.utiliser_tour(c) and bool((c.get("tour") or {}).get("veille_en_quittant", True))
