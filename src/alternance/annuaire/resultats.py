import time

import annuaire


def resultats(depts, naf, codes_effectif):
    """Entreprises actives de ces activités dans ces départements, page après page (25 par page)."""
    parametres = {"departement": ",".join(depts), "activite_principale": ",".join(naf),
                  "etat_administratif": "A", "per_page": 25}
    if codes_effectif:
        parametres["tranche_effectif_salarie"] = ",".join(codes_effectif)
    page, total = 1, 1
    while page <= min(total, annuaire.PAGES_MAX):
        d = annuaire.lire_json(annuaire.URL_RECHERCHE, {**parametres, "page": page})
        total = d.get("total_pages") or 0
        yield from d.get("results") or []
        page += 1
        if page <= total:
            time.sleep(annuaire.PAUSE_S)
