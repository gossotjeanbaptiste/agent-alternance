import planification


def supprimer(id_tache):
    """Supprime une tâche de LMAgent (LMAgent_<routine>_<HHMM>, ou LMAgent_<routine> des versions précédentes)."""
    if not planification.NOM_TACHE.match(id_tache or ""):
        return False, "Tâche inconnue."
    r = planification._schtasks("/Delete", "/TN", id_tache, "/F")
    if r.returncode != 0:
        return False, f"Suppression impossible : {(r.stderr or r.stdout).strip()}"
    return True, "Passage programmé supprimé."
