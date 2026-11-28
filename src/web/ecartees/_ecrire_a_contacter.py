import ecartees


def _ecrire_a_contacter(s, entetes, l):
    """Ajoute l'entreprise écartée l à la fin de la feuille « À contacter » (candidature spontanée)."""
    valeurs = {"Entreprise": l["Entreprise"], "Poste": "Candidature spontanée", "Lieu": l["Adresse"],
               "Infos": ecartees._infos(l), "Site": ecartees._site(l.get("Site"))}
    ligne = s.ac.max_row + 1
    for col, v in valeurs.items():
        s.ac.cell(ligne, entetes[col] + 1, v)
