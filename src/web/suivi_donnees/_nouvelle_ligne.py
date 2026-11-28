from datetime import date


def _nouvelle_ligne(vals, statut, envoi):
    """Valeurs de la ligne ajoutée au tableau : date d'envoi (aujourd'hui pour une candidature déjà faite),
    dernière action et, pour « Candidaté (mail) », relance prévue comme pour un envoi repéré par le script."""
    aujourd_hui = date.today()
    lignes = {**vals, "Date ajout": aujourd_hui, "Statut": statut, "Nb relances": 0,
              "Source": vals["Source"] or "Ajout manuel"}
    if statut.startswith("Candidaté") or statut in ("Relancé", "Relance programmée"):
        envoi = envoi or aujourd_hui
    if envoi:
        lignes.update({"Date envoi": envoi, "Dernière action": envoi})
        if statut == "Candidaté (mail)":           # suivie et relancée comme une candidature envoyée par le script
            from jours import date_relance
            lignes["Relance prévue"] = date_relance(envoi)
    return lignes
