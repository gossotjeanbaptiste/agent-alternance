import planification


def planifier(nom, heure, fois=1):
    """Ajoute (ou remplace, même routine et même heure) une tâche quotidienne de fois passages.
    Renvoie (ok, message)."""
    import lmagent
    import reglages
    if nom not in planification.ROUTINES:
        return False, "Routine inconnue."
    if not planification.HEURE.fullmatch(heure or ""):
        return False, "Heure au format HH:MM attendue (ex. 10:00)."
    try:
        fois = int(fois)
    except (TypeError, ValueError):
        return False, "Nombre de passages invalide."
    maxi = int(reglages.valeur("interface.passages_max"))
    if not 1 <= fois <= maxi:
        return False, f"Nombre de passages entre 1 et {maxi}."
    commande = planification.subprocess.list2cmdline(lmagent.commande_soi() + ["--routine", nom, "--fois", str(fois)])
    r = planification._schtasks("/Create", "/TN", planification.nom_tache(nom, heure), "/TR", commande, "/SC", "DAILY", "/ST", heure, "/F")
    if r.returncode != 0:
        return False, f"Planification impossible : {(r.stderr or r.stdout).strip()}"
    return True, f"« {nom} » planifiée tous les jours à {heure}" + (f" ({fois} passages)." if fois > 1 else ".")
