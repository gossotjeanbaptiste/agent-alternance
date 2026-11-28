from chrome import navigateurs


def nom(cle):
    return navigateurs.NAVIGATEURS[cle][0] if cle in navigateurs.NAVIGATEURS else "ton navigateur par défaut"
