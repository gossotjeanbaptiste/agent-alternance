from tableau import statuts


def ancien_statut(statut, notes, source=""):
    """Anciens noms de statut -> nouveaux (« Envoyé », « Candidaté (hors mail) »)."""
    if statut == "Envoyé":
        return statuts.MAIL
    if statut == "Candidaté (hors mail)":
        n = (notes or "").lower()
        via = n.split("candidature via", 1)[1] if "candidature via" in n else ""
        if via:
            return statuts.statut_par_canal(via)
        if "bonne alternance" in (source or "").lower():  # envoyée depuis la page « À postuler »
            return statuts.C_LBA
        return statuts.C_AUTRE
    return statut
