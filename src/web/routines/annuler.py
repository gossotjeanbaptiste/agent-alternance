import routines


def annuler():
    """Arrête la routine lancée depuis l'interface, passages suivants compris (tout l'arbre de processus).
    Ce qui était fait reste fait (tableau et lettres enregistrés d'un seul coup : jamais à moitié écrits) ;
    le modèle, qu'elle n'a pas pu décharger, l'est ensuite en arrière-plan. Renvoie (ok, message)."""
    p = routines.ROUTINE["proc"]
    if not routines.lancee_ici():
        return routines._annuler_externe()
    routines.subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True,
                   creationflags=getattr(routines.subprocess, "CREATE_NO_WINDOW", 0))
    try:
        p.wait(timeout=15)
    except routines.subprocess.TimeoutExpired:
        return False, "La routine ne s'arrête pas : réessaie dans un instant."
    routines.ROUTINE["annulee"] = True
    import avancement
    avancement.annulee()
    return routines._apres_annulation(routines.ROUTINE["fichier"])
