import relations


def correspondances(lignes_suivi, les_relations):
    """Pour chaque relation dont l'entreprise est dans le tableau (nom identique ou contenu dans l'autre)."""
    entreprises = {}
    for l in lignes_suivi:
        k = relations.norm(l.get("Entreprise"))
        if len(k) >= 4:
            entreprises.setdefault(k, l)
    trouves = []
    for r in les_relations:
        k = relations.norm(r.get("Company"))
        if len(k) < 4:
            continue
        l = entreprises.get(k) or next((v for e, v in entreprises.items() if e in k or k in e), None)
        if l:
            trouves.append({"entreprise": l.get("Entreprise"), "statut": l.get("Statut"),
                            "nom": f"{r.get('First Name', '')} {r.get('Last Name', '')}".strip(),
                            "poste": r.get("Position"), "url": r.get("URL")})
    return sorted(trouves, key=lambda t: (str(t["entreprise"]).lower(), t["nom"]))
