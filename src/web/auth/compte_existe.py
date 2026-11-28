import auth


def compte_existe():
    d = auth._lire()
    return bool(d.get("identifiant") and d.get("mot_de_passe"))
