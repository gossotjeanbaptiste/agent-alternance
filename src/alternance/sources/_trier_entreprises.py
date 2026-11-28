import sources


def _trier_entreprises(data, v, c):
    """Entreprises d'une réponse de l'API (les vraies offres d'abord, puis les entreprises susceptibles de recruter) :
    (retenues, libellés des écartées, lignes à noter dans entreprises_refusees.csv)."""
    out, ecartees, a_noter = [], [], []
    for item in (data.get("jobs") or []) + (data.get("recruiters") or []):
        wp = item.get("workplace") or {}
        offer = item.get("offer") or {}
        nom = wp.get("brand") or wp.get("name") or wp.get("legal_name")
        if not nom:
            continue
        naf_info = (wp.get("domain") or {}).get("naf") or {}
        naf = naf_info.get("label") or ""
        # candidature spontanée : seulement les entreprises dont l'activité est l'informatique
        # (logiciel ou matériel). Les vraies offres d'emploi passent toujours (poste déjà ciblé).
        if not offer and not sources.activite_acceptee(naf_info.get("code"), c):
            ecartees.append(f"{nom} ({naf or 'activité inconnue'})")
            a_noter.append(sources._fiche_ecartee(nom, item, naf_info, naf, v))
            continue
        out.append(sources._fiche_retenue(nom, item, naf, v))
    return out, ecartees, a_noter
