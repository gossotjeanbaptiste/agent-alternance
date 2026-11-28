import candidatures


def _chercher_adresse(o):
    """Pas d'adresse : on cherche le site de l'entreprise (s'il n'est pas connu), puis une adresse ou un formulaire
    de contact sur ce site (o complété sur place)."""
    if not o.get("site"):
        o["site"] = candidatures.trouver_site(o["entreprise"], o.get("lieu"))
    if o.get("site"):
        trouve = candidatures.explorer_site(o["site"], lieu=o.get("lieu") or "")
        o["site"], o["email"], o["formulaire"] = trouve["site"], trouve["email"], trouve["formulaire"]
        if trouve.get("ecarte"):   # site d'une entreprise hors de France : rien n'en est gardé
            candidatures.say(f"   🌍 {o['entreprise']} : site écarté ({trouve['ecarte']})")
