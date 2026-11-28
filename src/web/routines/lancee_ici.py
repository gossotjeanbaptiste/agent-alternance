import routines


def lancee_ici():
    """Vrai si la routine lancée par cette interface tourne encore."""
    p = routines.ROUTINE["proc"]
    return p is not None and p.poll() is None
