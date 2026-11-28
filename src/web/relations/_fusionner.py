import relations


def _fusionner(nouvelles):
    """Ajoute les relations absentes (même profil, ou même nom dans la même entreprise = déjà là). Renvoie le nombre ajouté."""
    actuelles = relations.lire_relations() or []
    vues = {relations._cle(r) for r in actuelles}
    ajout = []
    for r in nouvelles:
        r = {c: str(r.get(c) or "").strip() for c in relations.COLONNES}
        if (r["First Name"] or r["Last Name"]) and relations._cle(r) not in vues:
            vues.add(relations._cle(r))
            ajout.append(r)
    if ajout or not relations.FICHIER.exists():
        relations._enregistrer(actuelles + ajout)
    return len(ajout)
