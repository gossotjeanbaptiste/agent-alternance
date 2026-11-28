import maj_tableau


def _infos_ligne(s, row, messagerie):
    """Ce que la messagerie dit d'une ligne : statut, adresses, envois, envoi programmé, brouillon en attente."""
    mails = maj_tableau.adresses(s.get(row, "Email"))       # plusieurs adresses possibles (« a@x.fr; b@x.fr »)
    envois, programmes, brouillons = messagerie["envois"], messagerie["programmes"], messagerie["brouillons"]
    return {
        "statut": s.get(row, "Statut") or "",
        "a_adresse": bool(mails),
        "mes_envois": sorted({(e[0], e[1]): e for a in mails for e in envois.get(a, [])}.values(), key=lambda x: x[0]),
        "programmee": next((a for a in mails if a in programmes), None),
        "en_brouillon": any(a in brouillons for a in mails),
        "derniere": maj_tableau.as_date(s.get(row, "Dernière action")) or maj_tableau.as_date(s.get(row, "Date envoi")),
        "ent": s.get(row, "Entreprise"),
    }
