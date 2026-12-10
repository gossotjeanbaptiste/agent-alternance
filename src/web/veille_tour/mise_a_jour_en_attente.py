def mise_a_jour_en_attente():
    """Une mise à jour de Windows attend-elle un redémarrage sur la tour (lecture seule) ? Elle s'installerait à
    l'extinction, et la session ne se rouvrirait pas seule. False sans réponse ou sans tour."""
    try:
        import tour
        w = tour.etat_windows(timeout=10)
    except Exception:
        return False
    return bool(w and w["maj"])
