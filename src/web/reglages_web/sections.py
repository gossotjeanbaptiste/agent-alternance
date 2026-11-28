import commun
import reglages
import reglages_web


def sections():
    """[(titre, [champ, …])] pour la page ; la section Tour n'apparaît que sur la branche avec la tour."""
    donnees = {f: reglages_web._lire(f) for f in reglages_web.FICHIERS}
    import tour_web
    avec_tour = tour_web.tour is not None and commun.agent.utiliser_tour(donnees["agent"])
    res = {}
    for r in reglages.REGLAGES:
        if r["tour"] and not avec_tour:
            continue
        v = reglages.lire_chemin(donnees[r["fichier"]], r["chemin"], r["defaut"])
        if (r["fichier"], r["chemin"]) == ("agent", "utiliser_tour"):
            v = commun.agent.utiliser_tour(donnees["agent"])   # déduit des serveurs s'il n'est pas écrit
        res.setdefault(r["section"], []).append({
            **r, "cle": f"{r['fichier']}|{r['chemin']}", "valeur": reglages_web._affichage(r, v),
            "defini": bool(v) if r["type"] == "secret" else True,
            "lignes": max(3, min(40, len(reglages_web._affichage(r, v).splitlines()) + 1)) if r["type"] in ("liste", "json") else 0})
    return list(res.items())
