import maj_tableau


def _brouillon_avec_adresse(s, row, i, stats):
    """Candidature en brouillon (avec adresse). Vrai s'il faut enregistrer (question posée)."""
    ent = i["ent"]
    if i["mes_envois"]:
        d = i["mes_envois"][0][0].date()
        s.set(row, "Statut", maj_tableau.MAIL)
        s.set(row, "Date envoi", d)
        s.set(row, "Dernière action", d)
        s.set(row, "Relance prévue", maj_tableau.date_relance(d))
        print(f"✅ {ent} : envoyé le {d:%d/%m} (trouvé dans Éléments envoyés)")
        stats["auto"] += 1
        return False
    if i["programmee"]:
        print(f"⏰ {ent} : candidature dans la Boîte d'envoi, envoi programmé")
        stats["attente"] += 1
        return False
    if i["en_brouillon"]:
        stats["attente"] += 1
        return False  # le brouillon attend toujours dans Outlook : rien à demander
    maj_tableau.titre(s, row)
    r = maj_tableau.demander(f"Le brouillon n'est plus dans {maj_tableau.nom_messagerie()} et aucun envoi n'est trouvé. Qu'as-tu fait ?", {
        "1": "Envoyé par mail (depuis une autre boîte, ou je l'ai réécrit)",
        "2": "Postulé autrement (site, formulaire, La Bonne Alternance, LinkedIn...)",
        "3": "Abandonné, je ne postule pas",
        "4": "Retirer du tableau (la recherche pourra la reproposer)"})
    maj_tableau.appliquer_candidature(s, row, r, stats)
    return True
