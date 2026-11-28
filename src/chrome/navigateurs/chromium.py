from chrome import navigateurs


def chromium(cle):
    """Bâti sur Chromium (pilotable, extension LMAgent installable) ; le navigateur par défaut s'il l'est."""
    if cle == navigateurs.DEFAUT:
        cle = navigateurs.par_defaut()
    return cle == "chrome" or (cle in navigateurs.NAVIGATEURS and navigateurs.NAVIGATEURS[cle][2])
