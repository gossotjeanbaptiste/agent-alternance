import maj_tableau


def _relance_repondue(s, row, r, stats):
    """Réponse à la question sur un brouillon de relance disparu. Vrai s'il faut enregistrer."""
    nb = int(s.get(row, "Nb relances") or 0)
    if r == "1":
        d = maj_tableau.demander_date()
        s.set(row, "Statut", "Relancé")
        s.set(row, "Dernière action", d)
        s.set(row, "Relance prévue", maj_tableau.date_relance(d) if nb < maj_tableau.CFG["relances_max"] else None)
    elif r == "2":
        nb = max(0, nb - 1)
        s.set(row, "Nb relances", nb)
        s.set(row, "Statut", "Relancé" if nb else maj_tableau.MAIL)
    elif r == "3":
        s.set(row, "Statut", "Sans réponse")
        s.set(row, "Relance prévue", None)
    else:
        stats["passées"] += 1
        return False
    stats["réponses"] += 1
    return True
