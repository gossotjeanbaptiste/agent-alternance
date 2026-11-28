import categories_reglages


def categorie_de(section, chemin):
    if chemin in categories_reglages.SIGNATURES:
        return "signatures"
    if chemin in categories_reglages.AVANCES:
        return "avance"
    return next((cle for cle, _, _, sections in categories_reglages.CATEGORIES if section in sections), "avance")
