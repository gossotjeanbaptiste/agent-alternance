from collections import Counter
import statistiques


def etapes(lignes):
    """[{num (couleur), nom, n, part (%), statuts: [(statut, n)]}] dans l'ordre d'ETAPES (étapes vides comprises)."""
    groupes = {nom: Counter() for nom, _ in statistiques.ETAPES}
    for l in lignes:
        st = l.get("Statut") or "?"
        nom = next((nom for nom, statuts in statistiques.ETAPES if st in statuts), statistiques.ETAPES[-1][0])
        groupes[nom][st] += 1
    total = max(1, len(lignes))
    return [{"num": i + 1, "nom": nom, "n": sum(c.values()), "part": round(100 * sum(c.values()) / total, 1),
             "statuts": c.most_common()} for i, (nom, c) in enumerate(groupes.items())]
