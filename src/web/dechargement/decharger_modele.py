import dechargement


def decharger_modele():
    """Décharge le modèle des routines là où il est chargé (tour, ce PC) : une routine arrêtée de force n'a pas pu
    le faire. LM Studio reste ouvert ; seul le modèle réglé dans config.json est concerné."""
    import agent
    modele = agent.CONFIG.get("modele")
    dechargees = sum(dechargement._decharger_sur(base, modele) for base in dechargement._bases_des_serveurs())
    try:
        dechargees += int(agent.npu.arreter())   # OpenVINO (NPU) lancé par la routine
    except Exception:
        pass
    return dechargees
