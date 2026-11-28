from suivi import reponses


def _rattachees(p, l):
    """Mails reçus depuis l'envoi qui concernent cette candidature : même adresse, même domaine s'il est propre à
    l'entreprise dans le tableau (ex. un domaine d'université sur 2 lignes -> adresse exacte uniquement), outil à
    son nom (…@entreprise.on.crisp.email), mot distinctif du nom dans l'adresse (prenom.entreprise@gmail.com),
    ou contenu (signature) qui ne désigne qu'elle."""
    def dom_ok(a):
        dom = reponses.domaine(a)
        return bool(dom) and dom not in reponses.DOMAINES_PERSO and dom not in reponses.CFG.get("domaines_ignores", [])             and p.nb_domaines[dom] == 1
    mails = [(a, dom_ok(a)) for a in (l.mails or [l.mail])]
    distinctifs = p.distinctifs.get(reponses.norm(l.ent), set())
    ligne = l.row[0].row
    reps = []
    for m in p.recus:
        if m["date"].date() < l.depuis or not reponses.est_adresse(m["de"]) or m in p.ndr:
            continue
        par_adresse = any(reponses.correspond(m["de"], a, ok, distinctifs) for a, ok in mails)
        par_contenu = p.par_contenu.get(id(m), (None,))[0] == ligne
        if par_contenu and not par_adresse:
            reponses.say(f"   🔎 {l.ent} : mail de {m['de']} reconnu grâce à son contenu ({', '.join(p.par_contenu[id(m)][1])})")
        if par_adresse or par_contenu:
            reps.append(m)
            p.rattaches.add(id(m))
    return reps
