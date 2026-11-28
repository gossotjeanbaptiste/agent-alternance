from suivi import ailleurs


def _lire_un_mail(m, compte):
    """Lecture d'un mail reçu : par son format connu, sinon par le modèle (au plus MAX_MODELE par passage).
    Renvoie le Lu, None (lu par le modèle : rien à voir, mail noté comme lu), ou ... (rien à voir d'après son format,
    ou pas lu ce passage : modèle injoignable ou plafond atteint ; mail pas noté). compte : {"modele", "attente"}."""
    try:
        lu = ailleurs.lire_format_connu(m)
        if lu is None:
            return ...                            # rien à voir (lecture sans le modèle : pas besoin de le noter)
        if lu is ...:
            if compte["modele"] >= ailleurs.MAX_MODELE:
                compte["attente"] += 1
                return ...
            compte["modele"] += 1
            lu = ailleurs.lire_avec_le_modele(m)
    except ailleurs.ModeleInjoignable:
        compte["attente"] += 1
        return ...
    return lu
