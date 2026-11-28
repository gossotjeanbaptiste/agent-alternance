def disque(paires, max_parts=5, couleurs=None):
    """Parts d'un graphique en disque : [{nom, n, part (%), debut, longueur (sur 100), couleur (1 à 6)}].
    Au-delà de max_parts, le reste est regroupé dans « Autres » (gris, couleur 6) : jamais de teinte inventée.
    couleurs : {nom: "RRGGBB"} pour des parts qui ont déjà leur couleur (statuts : refus, réponse positive…)."""
    paires = [(str(k), int(n)) for k, n in paires if n]
    if len(paires) > max_parts + 1:
        paires = paires[:max_parts] + [("Autres", sum(n for _, n in paires[max_parts:]))]
    total, debut, res = sum(n for _, n in paires), 0.0, []
    for i, (nom, n) in enumerate(paires):
        longueur = 100 * n / total
        res.append({"nom": nom, "n": n, "part": round(longueur), "debut": round(debut, 2), "longueur": round(longueur, 2),
                    "couleur": 6 if nom == "Autres" else min(i + 1, 5), "hex": (couleurs or {}).get(nom, "")})
        debut += longueur
    return res
