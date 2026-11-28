def canal(statut):
    """« Candidaté (mail) » → « mail » ; les autres statuts envoyés comptent comme « mail »."""
    s = statut or ""
    if s.startswith("Candidaté (") and s.endswith(")"):
        return s[len("Candidaté ("):-1]
    return "mail"
