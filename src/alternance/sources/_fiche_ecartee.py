def _fiche_ecartee(nom, item, naf_info, naf, v):
    """Ligne de entreprises_refusees.csv pour une entreprise écartée par le filtre d'activité."""
    wp = item.get("workplace") or {}
    loc = wp.get("location") or {}
    code = f" ({naf_info['code']})" if naf_info.get("code") else ""
    return {"Entreprise": nom.title() if nom.isupper() else nom, "SIRET": str(wp.get("siret") or ""),
            "Code NAF": naf_info.get("code") or "", "Activité": naf or "inconnue",
            "Adresse": loc.get("address") or "", "Site": wp.get("website") or "",
            "Recherche": v["nom"],
            "Raison": f"Activité hors informatique : {naf or 'inconnue'}{code}"}
