import mails


def est_a_trouver(adresse):
    """Vrai pour une adresse de remplacement (brouillon dont l'adresse reste à trouver)."""
    return str(adresse or "").strip().lower().endswith(mails.A_TROUVER)
