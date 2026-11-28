import auth


def attente_restante():
    return max(0, int(auth.ECHECS["jusqua"] - auth.time.time() + 0.999))
