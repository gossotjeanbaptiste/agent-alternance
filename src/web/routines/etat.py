from pathlib import Path
import routines


def etat():
    """Routine lancée ici (en cours ou dernière), sinon routine programmée en cours ; avec son avancement."""
    import avancement
    p = routines.ROUTINE["proc"]
    d = routines.externe()
    if d:
        sortie = routines.fichier_du_journal(Path(d.get("sortie") or "").name, prefixe="web_") if d.get("sortie") else None
        return {"en_cours": True, "externe": True, "annulee": False, "code": None,
                "nom": routines.NOMS.get(d.get("routine"), d.get("routine")) + " (programmée)",
                "debut": str(d.get("debut") or "")[11:19], "avancement": d,
                "sortie": routines.fin_de_fichier(sortie, 400) if sortie else "Journal non disponible (routine lancée depuis le code, "
                                                                       "sa sortie va dans sa propre fenêtre)."}
    ici = routines.lancee_ici()
    return {
        "en_cours": ici,
        "externe": False,
        "annulee": bool(routines.ROUTINE.get("annulee")) and not ici,
        "nom": routines.ROUTINE["nom"],
        "debut": routines.ROUTINE["debut"].strftime("%H:%M:%S") if routines.ROUTINE["debut"] else None,
        "code": None if p is None or p.poll() is None else p.returncode,
        "avancement": avancement.lire() if ici else None,
        "sortie": routines.fin_de_fichier(routines.ROUTINE["fichier"], 400) if routines.ROUTINE["fichier"] else "",
    }
