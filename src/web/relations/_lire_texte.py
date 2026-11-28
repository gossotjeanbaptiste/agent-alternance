import csv


def _lire_texte(texte):
    lignes = texte.splitlines()
    debut = next((i for i, l in enumerate(lignes) if l.lstrip("﻿").startswith("First Name")), None)
    if debut is None:
        return None
    lignes[debut] = lignes[debut].lstrip("﻿")
    return list(csv.DictReader(lignes[debut:]))
