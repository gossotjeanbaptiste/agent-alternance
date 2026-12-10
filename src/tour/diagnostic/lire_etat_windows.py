def lire_etat_windows(sortie):
    """{"session": bool, "maj": bool} d'après la sortie d'etat_windows, None sans réponse (testable sans la tour)."""
    if not sortie or "SESSION=" not in sortie:
        return None
    v = dict(l.split("=", 1) for l in sortie.splitlines() if "=" in l)
    return {"session": bool(v.get("SESSION", "").strip()), "maj": v.get("MAJ", "").strip() == "True"}
