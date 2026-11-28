def infos_du_tableau(notes):
    """Ce que le tableau sait vraiment de l'entreprise (colonne Notes) : activité officielle et site, pour le modèle."""
    import re
    morceaux = [m.strip() for m in str(notes or "").split("|")]
    return " | ".join(m for m in morceaux if re.match(r"(Activité|Site) : \S", m))
