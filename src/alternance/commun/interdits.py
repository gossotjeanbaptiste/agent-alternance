import commun


def interdits():
    """Bloc à placer à la fin d'une consigne d'écriture : ce que tu ne veux surtout pas dans le texte
    (alternance/donnees/interdits.md, relu à chaque fois : une modification compte tout de suite).
    Les lignes vides et celles qui commencent par « # » ou « > » (titres, explications) sont ignorées."""
    try:
        lignes = commun.INTERDITS.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return ""
    regles = [l.strip() for l in lignes if l.strip() and not l.lstrip().startswith(("#", ">"))]
    if not regles:
        return ""
    return ("\n\nINTERDIT dans ce texte (consignes strictes du candidat, à respecter absolument) :\n"
            + "\n".join(r if r.startswith(("-", "*")) else "- " + r for r in regles) + "\n")
