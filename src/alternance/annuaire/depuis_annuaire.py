import annuaire


def depuis_annuaire():
    """Entreprises proches, de la plus proche à la plus lointaine (une seule fois par établissement).
    Réglage « annuaire.departements » rempli : tous ces départements, sans limite de distance ;
    vide : les départements autour des points de départ, à moins de « annuaire.rayon_km »."""
    r = annuaire.reglages.valeur
    if not r("annuaire.actif"):
        return
    pts = annuaire.points()
    choisis = [str(d).strip() for d in r("annuaire.departements") or [] if str(d).strip()]
    km = None if choisis else r("annuaire.rayon_km")
    depts = sorted(set(choisis)) if choisis else (annuaire.departements(pts, km) if pts else [])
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
    liste = ", ".join(depts)
    zone = f"dans les départements {liste}" if km is None else f"à moins de {km} km (départements {liste})"
    annuaire.say(f"   📒 Annuaire des entreprises : {len(trouves)} établissement(s) {zone}")
    yield from (o for _, o in sorted(trouves.values(), key=lambda t: t[0]))
