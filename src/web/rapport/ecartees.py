from datetime import date


def ecartees(debut, fin):
    """Entreprises écartées par le filtre d'activité pour la première fois entre debut et fin (sans doublon :
    les journaux, eux, la notent à chaque recherche)."""
    import refus
    n = 0
    for l in refus.lire().values():
        try:
            j, m, a = (int(x) for x in str(l.get("Première fois") or "").split("/"))
            n += debut <= date(a, m, j) <= fin
        except ValueError:
            continue
    return n
