import reponses as reponses_paquet


def lettres():
    """{lien: lettre} des candidatures par formulaire."""
    return {lien: d["lettre"] for lien, d in reponses_paquet.lire().items() if d.get("lettre")}
