import commun
import candidatures


def _examiner(o, deja, compte, nb_choisies, n):
    """Vrai si l'entreprise o peut être retenue ; faux si elle est déjà connue (tableau, ou même domaine que son
    adresse trouvée). deja : (noms, domaines, sirets) ; compte : {"recherches", "maxi"} (sites fouillés).
    Un site fouillé il y a peu (sites_connus) n'est pas refouillé : le résultat gardé est repris, sans compter."""
    if candidatures.deja_contactee(o, *deja):
        return False
    if not o.get("email"):
        jours = candidatures.CFG["la_bonne_alternance"].get("jours_recherche_site", 7)
        connu = candidatures.sites_connus.retrouver(o, jours)
        if connu is not None:
            o.update({k: v for k, v in connu.items() if v or k != "site"})   # un site déjà donné est gardé
        elif compte["recherches"] < compte["maxi"]:
            compte["recherches"] += 1
            commun.etape("Recherche des sites et adresses", f"{o['entreprise']} — {nb_choisies}/{n} retenue(s)",
                         ligne=f"   ⏳ Recherche du site et de l'adresse de {o['entreprise']}…")
            candidatures._chercher_adresse(o)
            candidatures.sites_connus.noter(o, jours)
        if o.get("email") and candidatures.deja_contactee(o, *deja):  # même domaine déjà contacté
            return False
    return True
