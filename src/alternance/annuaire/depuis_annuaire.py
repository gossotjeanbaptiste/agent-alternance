import annuaire


def depuis_annuaire():
    """Entreprises proches, de la plus proche à la plus lointaine (une seule fois par établissement)."""
    r = annuaire.reglages.valeur
    if not r("annuaire.actif"):
        return
    pts, km = annuaire.points(), r("annuaire.rayon_km")
    depts = annuaire.departements(pts, km) if pts else []
    if not depts:
        annuaire.say("   ⚠️ Annuaire des entreprises : aucun point de départ en France (réglage « Points de départ »)")
        return
    trouves = {}
    try:
        for res in annuaire.resultats(depts, r("annuaire.naf"), annuaire.tranches(r("annuaire.effectif_min"))):
            for e, d, p in annuaire.proches(res, pts, km):
                trouves.setdefault(e.get("siret") or id(e), (d, annuaire.candidat(res, e, d, p)))
    except Exception as e:   # coupure en cours de route : on garde ce qui est déjà trouvé
        annuaire.say(f"   ⚠️ Annuaire des entreprises : {e}")
    annuaire.say(f"   📒 Annuaire des entreprises : {len(trouves)} établissement(s) à moins de {km} km "
                 f"(départements {', '.join(depts)})")
    yield from (o for _, o in sorted(trouves.values(), key=lambda t: t[0]))
