import annuaire


def candidat(resultat, etablissement, distance, point):
    """Entreprise au format des autres sources (candidature spontanée, adresse et site à chercher ensuite)."""
    code = resultat.get("activite_principale") or etablissement.get("activite_principale") or ""
    activite = annuaire.ACTIVITES.get(code, code)
    return {"entreprise": annuaire.nom_entreprise(resultat, etablissement), "poste": "Candidature spontanée",
            "lieu": etablissement.get("adresse") or "", "contact": "", "email": "", "site": "", "telephone": "",
            "siret": str(etablissement.get("siret") or ""), "lien": "", "lba_postulable": False,
            "activite": activite, "infos": f"Activité : {activite}" if activite else "",
            "source": f"Annuaire des entreprises ({point}, {round(distance)} km)"}
