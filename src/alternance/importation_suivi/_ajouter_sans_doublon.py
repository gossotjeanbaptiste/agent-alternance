import importation_suivi


def _ajouter_sans_doublon(s, lignes):
    """Ajoute au tableau s les lignes dont l'entreprise n'y est pas déjà (même nom dans la même ville, même domaine
    mail…), ni plus haut dans le fichier importé. Renvoie (ajoutées, déjà présentes)."""
    t = importation_suivi.tableau
    noms, domaines, sirets = s.deja_vus()
    ajoutees = doublons = 0
    for ligne in lignes:
        o = {"entreprise": ligne["Entreprise"], "lieu": ligne.get("Lieu", ""), "email": ligne.get("Email", "")}
        if t.deja_contactee(o, noms, domaines, sirets):
            doublons += 1
            continue
        s.add(**ligne)
        t.retenir(noms, o)
        ajoutees += 1
    return ajoutees, doublons
