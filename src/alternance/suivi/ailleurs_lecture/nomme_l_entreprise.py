from suivi import ailleurs_lecture


def nomme_l_entreprise(m):
    """Vrai pour un mail de La Bonne Alternance dont l'objet nomme l'entreprise : lu par son format (ailleurs.py),
    plus sûr que le rattachement d'après le contenu."""
    return ailleurs_lecture._plateforme(m["de"]) == "La Bonne Alternance" and bool(ailleurs_lecture.SUJETS_LBA.match(m["sujet"].strip()))
