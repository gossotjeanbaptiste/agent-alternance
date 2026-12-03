import routines


def retirer_de_la_file(position=None):
    """Retire la routine en attente à cette position (1 = la prochaine) ; sans position, vide toute la file.
    Renvoie le nombre de routines retirées."""
    with routines.VERROU_FILE:
        if position is None:
            n = len(routines.FILE)
            routines.FILE.clear()
            return n
        if not 1 <= position <= len(routines.FILE):
            return 0
        del routines.FILE[position - 1]
        return 1
