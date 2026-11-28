import lba_recherche


def _meme_entreprise(item, entreprise, siret):
    wp = item.get("workplace") or {}
    if siret:
        return str(wp.get("siret") or "") == siret
    noms = {lba_recherche.norm(wp.get(k)) for k in ("brand", "name", "legal_name")} - {""}
    return lba_recherche.norm(entreprise) in noms
