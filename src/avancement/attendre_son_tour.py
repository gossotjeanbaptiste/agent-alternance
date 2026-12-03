import emplacements
import avancement


def attendre_son_tour(nom):
    """Une seule routine à la fois, même programmée par le Planificateur de tâches (sinon deux routines chargent le
    tableau et la dernière enregistrée efface le travail de l'autre) : verrou du système sur taches/routine.verrou,
    gardé ouvert jusqu'à la fin du processus (libéré tout seul s'il est arrêté net). Attend qu'il se libère."""
    if avancement.VERROU:   # déjà pris par ce processus
        return
    import msvcrt
    f = emplacements.dossier("taches") / "routine.verrou"
    f.parent.mkdir(parents=True, exist_ok=True)
    poignee, annonce = open(f, "a+b"), False
    while True:
        try:
            msvcrt.locking(poignee.fileno(), msvcrt.LK_NBLCK, 1)
            avancement.VERROU = poignee
            return
        except OSError:
            if not annonce:
                autre = (avancement.en_cours() or {}).get("routine") or "une autre"
                print(f"⏳ Routine « {autre} » déjà en cours : « {nom} » attend qu'elle se termine…", flush=True)
                annonce = True
            avancement.time.sleep(avancement.ATTENTE_VERROU_S)
