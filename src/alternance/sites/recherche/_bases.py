from sites import recherche


def _bases(nom):
    """Débuts de domaine à essayer : « Lambert Morel » -> lambertmorel, lambert-morel ; [] si nom trop générique."""
    tous = [m for m in recherche._norm(nom).split() if m not in recherche.JURIDIQUE]  # « N Tech Services » -> n, tech, services
    utiles = recherche._mots(nom)
    if not utiles:  # que des mots génériques : impossible de deviner sans se tromper
        return []
    sigle = [m for m in recherche._mots_nom(nom) if m not in recherche.JURIDIQUE]
    if sigle != tous:
        tous = sigle
    bases = []
    for mots in (tous, utiles):
        if mots:
            bases += ["".join(mots), "-".join(mots)]
    if len(tous) >= 2 and len(tous[0]) <= 2:  # « N Tech » -> ntech
        bases.append(tous[0] + tous[1])
    return [b for b in dict.fromkeys(bases) if len(b.replace("-", "")) >= 5]
