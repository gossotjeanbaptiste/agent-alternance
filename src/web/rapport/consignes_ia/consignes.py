from rapport import consignes_ia


def consignes(type_):
    c = consignes_ia.ECOLE if type_ == "ecole" else consignes_ia.MOI
    return c["systeme"], f"""Rédige le rapport de recherche d'alternance de l'étudiant pour la période indiquée, en Markdown,
à partir UNIQUEMENT des données ci-dessous.

{consignes_ia._structure(c["titres"])}

{c["contenu"]}

{consignes_ia._REGLES}"""
