import refus
import sources


def depuis_lba():
    c = sources.CFG["la_bonne_alternance"]
    if not c["actif"]:
        return []
    if not c["jeton_api"]:
        sources.say("   ℹ️ La Bonne Alternance : pas de jeton API dans config_alternance.json, source ignorée")
        return
    villes = sources.ordre_pondere(c)  # les villes au poids fort passent en premier (plus souvent)
    for v in villes:
        data = sources._interroger_lba(c, v)
        if data is None:
            continue
        out, ecartees, a_noter = sources._trier_entreprises(data, v, c)
        if ecartees and sources.boucle.premier_passage():   # passages suivants : mêmes villes, mêmes écartées
            sources.say(f"   🚫 {v['nom']} : {len(ecartees)} entreprise(s) hors informatique écartée(s) "
                f"({', '.join(ecartees[:3])}{'…' if len(ecartees) > 3 else ''})")
        if ecartees:
            refus.noter(a_noter)  # liste complète : alternance/donnees/entreprises_refusees.csv
        yield from out
