def _chercher_fiche(s, row, entreprise):
    """Fiche La Bonne Alternance d'une candidature venue d'ailleurs : (lien, champs à noter) ou (None, raison)."""
    import lba_recherche
    notes = str(s.get(row, "Notes") or "")
    siret = lba_recherche.siret_de(notes)
    fiche, raison = lba_recherche.trouver(entreprise, siret, str(s.get(row, "Lieu") or "").strip())
    if not fiche:
        return None, raison
    champs = {"Lien": fiche["lien"]}
    if fiche["activite"] and "Activité :" not in notes:   # activité officielle : redonnée au modèle (NE_PAS_INVENTER)
        champs["Notes"] = " | ".join(x for x in (notes, f"Activité : {fiche['activite']}") if x)
    return fiche["lien"], champs
