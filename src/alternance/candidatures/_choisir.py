import candidatures


def _choisir(suivi, ol, n):
    """Les n entreprises du jour : 1) ta liste perso, 2) alertes LinkedIn, 3) La Bonne Alternance (gare par gare),
    4) entreprises proches de l'annuaire.
    Comptent comme candidatures valables : adresse mail réelle, ta liste perso, ou candidature spontanée possible
    sur La Bonne Alternance ; le reste sert de réserve (« adresse à trouver »), une seule fois par nom : un autre
    établissement d'une entreprise déjà dans le tableau ou déjà retenue donnerait le même brouillon."""
    noms, domaines, sirets = suivi.deja_vus()
    choix, sans_mail = [], []
    compte = {"recherches": 0, "maxi": candidatures.CFG["la_bonne_alternance"].get("recherches_site_max", 30)}
    ignorees = set()   # comptées une fois : les gares se chevauchent, la même entreprise revient souvent
    for source in (lambda: candidatures.depuis_a_contacter(suivi), lambda: candidatures.depuis_linkedin(ol),
                   candidatures.depuis_lba, candidatures.annuaire.depuis_annuaire):
        if len(choix) >= n:
            break
        for o in source():
            if not candidatures._examiner(o, (noms, domaines, sirets), compte, len(choix), n):
                ignorees.add(candidatures.norm(o["entreprise"]))
                continue
            valable = (o.get("email") or o.get("formulaire") or o["source"] == "Liste perso"
                       or o.get("lba_postulable"))
            if not valable and candidatures.norm(o["entreprise"]) in noms:   # même nom, autre ville, sans adresse
                ignorees.add(candidatures.norm(o["entreprise"]))
                continue
            candidatures._noter_retenue(o, noms, domaines, sirets)
            (choix if valable else sans_mail).append(o)
            if len(choix) >= n:
                break
    if ignorees:
        candidatures.say(f"   {len(ignorees)} entreprise(s) ignorée(s) car déjà présentes dans le tableau ou déjà retenues aujourd'hui")
    return choix + sans_mail[: max(0, n - len(choix))]
