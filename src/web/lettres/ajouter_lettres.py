import lettres


def ajouter_lettres(lignes):
    """Ajoute à chaque ligne « _lettre » (lettre + signature) si un brouillon existe. Renvoie un message d'erreur ou None."""
    try:
        brouillons, sig = lettres.lettres_et_signature()
    except Exception as e:
        return f"Lecture des lettres et brouillons impossible : {e}"
    import reponses
    deja = reponses.lire()
    from tableau import ADRESSE_A_TROUVER
    for l in lignes:
        # tri et filtres de la page : ville (comparable et lisible), source sans la ville de recherche
        l["_ville"], l["_villenom"] = lettres.cle_lieu(l.get("Lieu")), lettres.ville(l.get("Lieu"))
        l["_source"] = str(l.get("Source") or "").split(" (")[0].strip()
        l["_a_trouver"] = l.get("Statut") == ADRESSE_A_TROUVER
        l["_manque"] = []   # ce que le bouton « Écrire ce qui manque » rédigerait (candidatures par formulaire)
        if l["_a_trouver"]:   # brouillon sans destinataire : retrouvé par le nom de l'entreprise
            lettres._completer_a_trouver(l, brouillons)
        else:
            lettres._completer_candidature(l, brouillons, sig, deja)
    for l in lignes:
        l["_ferme"] = bool(lettres.CACHE["note"])
    return lettres.CACHE["note"]
