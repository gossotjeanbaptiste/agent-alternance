def _structure(titres):
    return ("Structure : un titre « # Rapport de recherche d'alternance » suivi des dates, puis exactement ces parties, "
            "avec ces titres mot pour mot et rien d'autre sur la ligne du titre :\n"
            + "\n".join(f"## {t}" for t in titres))
