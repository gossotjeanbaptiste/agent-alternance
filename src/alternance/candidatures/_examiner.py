import commun
import candidatures


def _examiner(o, deja, compte, nb_choisies, n):
    """Vrai si l'entreprise o peut être retenue ; faux si elle est déjà connue (tableau, ou même domaine que son
    adresse trouvée). deja : (noms, domaines, sirets) ; compte : {"recherches", "maxi"} (sites fouillés)."""
    if candidatures.deja_contactee(o, *deja):
        return False
    if not o.get("email") and compte["recherches"] < compte["maxi"]:
        compte["recherches"] += 1
        commun.etape("Recherche des sites et adresses", f"{o['entreprise']} — {nb_choisies}/{n} retenue(s)",
                     ligne=f"   ⏳ Recherche du site et de l'adresse de {o['entreprise']}…")
        candidatures._chercher_adresse(o)
        if o["email"] and candidatures.deja_contactee(o, *deja):  # même domaine déjà contacté
            return False
    return True
