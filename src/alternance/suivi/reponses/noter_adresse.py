from suivi import reponses


def noter_adresse(s, l, de):
    """Une vraie réponse arrive d'une autre adresse que celle du tableau (RH, recruteur) : elle est ajoutée à la
    colonne Email (« a@x.fr; b@x.fr »), sauf adresse de robot ou de filtre anti-spam."""
    de = de.strip().lower()
    deja = reponses.adresses(s.get(l.row, "Email"))
    if de in deja or reponses.ROBOTS.search(de):
        return
    s.set(l.row, "Email", "; ".join([*deja, de]))
    reponses.say(f"   ✉️ {l.ent} : adresse {de} ajoutée (réponse venue d'une autre adresse)")
