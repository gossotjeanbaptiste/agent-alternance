import annuaire


def tranches(mini):
    """Codes Insee des tranches d'effectif qui peuvent compter au moins « mini » salariés ([] : pas de filtre)."""
    if not mini or mini <= 0:
        return []
    bornes = list(annuaire.TRANCHES.items())
    res = []
    for i, (code, _) in enumerate(bornes):
        plafond = bornes[i + 1][1] - 1 if i + 1 < len(bornes) else float("inf")
        if plafond >= mini:
            res.append(code)
    return res
