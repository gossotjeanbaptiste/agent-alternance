from chrome import navigateurs


def reel(cle):
    """« defaut » remplacé par la clé du navigateur par défaut quand il est connu et trouvé sur le PC."""
    if cle == navigateurs.DEFAUT:
        d = navigateurs.par_defaut()
        if d in navigateurs.NAVIGATEURS and navigateurs.chemin(d):
            return d
    return cle
