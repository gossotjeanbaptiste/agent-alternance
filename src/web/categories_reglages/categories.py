import categories_reglages


def categories(sections):
    """sections : reglages_web.sections() -> [{cle, icone, titre, groupes: [(titre de section, [champ…])]}]."""
    res = {cle: {"cle": cle, "icone": icone, "titre": titre, "groupes": {}} for cle, icone, titre, _ in categories_reglages.CATEGORIES}
    for titre_section, champs in sections:
        for c in champs:
            groupe = "Fichier de signature HTML (au lieu de la signature ci-dessus)" if c["chemin"] in categories_reglages.SIGNATURES else titre_section
            res[categories_reglages.categorie_de(titre_section, c["chemin"])]["groupes"].setdefault(groupe, []).append(c)
    return [{**c, "groupes": list(c["groupes"].items())} for c in res.values()]
