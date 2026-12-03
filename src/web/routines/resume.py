import routines


def resume():
    """État de la routine en quelques champs, lu toutes les quelques secondes par chaque page pour annoncer sa fin
    (sans le journal ni l'avancement, plus lourds) : en cours, nom, code de sortie, annulée, notification voulue,
    numéro du lancement (une routine de la file d'attente qui démarre aussitôt : la fin de la précédente est vue),
    lancement (heure de début : étiquette de la notification, propre à chaque routine)."""
    import reglages
    notifier = bool(reglages.valeur("interface.notifier_fin_routine"))
    d = routines.externe()
    if d:   # routine programmée : son code de sortie n'est pas connu ici
        nom = routines.NOMS.get(d.get("routine"), d.get("routine"))
        return {"en_cours": True, "nom": f"{nom} (programmée)", "code": None, "annulee": False, "notifier": notifier,
                "numero": None, "lancement": str(d.get("debut") or d.get("pid") or "")}
    p, ici, debut = routines.ROUTINE["proc"], routines.lancee_ici(), routines.ROUTINE.get("debut")
    return {"en_cours": ici, "nom": routines.ROUTINE["nom"], "notifier": notifier, "numero": routines.ROUTINE.get("numero"),
            "lancement": debut.isoformat(timespec="seconds") if debut else "",
            "code": None if p is None or p.poll() is None else p.returncode,
            "annulee": bool(routines.ROUTINE.get("annulee")) and not ici}
