import auth


def identifiant():
    return auth._lire().get("identifiant", "")
