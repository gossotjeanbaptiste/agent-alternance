def canal(statut):
    """« Candidaté (LinkedIn) » → « LinkedIn » ; les candidatures relancées ou à réponse viennent d'un mail."""
    s = statut or ""
    if s.startswith("Candidaté (") and s.endswith(")"):
        return s[len("Candidaté ("):-1]
    return "mail"
