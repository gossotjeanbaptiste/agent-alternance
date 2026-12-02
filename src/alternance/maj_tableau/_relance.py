import maj_tableau


def _relance(s, row, i, programmes, stats):
    """Relance en brouillon ou programmée. Vrai s'il faut enregistrer."""
    ent = i["ent"]
    if i["mes_envois"] and i["derniere"] and i["mes_envois"][-1][0].date() > i["derniere"]:
        d = i["mes_envois"][-1][0].date()
        nb = int(s.get(row, "Nb relances") or 0)
        s.set(row, "Statut", "Relancé")
        s.set(row, "Dernière action", d)
        s.set(row, "Relance prévue", maj_tableau.date_relance(d) if nb < maj_tableau.CFG["relances_max"] else None)
        print(f"✅ {ent} : relance envoyée le {d:%d/%m} (trouvée dans Éléments envoyés)")
        stats["auto"] += 1
        return False
    if i["programmee"]:
        q = programmes[i["programmee"]]
        s.set(row, "Statut", "Relance programmée")
        print(f"⏰ {ent} : relance programmée{f' pour le {q:%d/%m à %H:%M}' if q else ''}")
        stats["attente"] += 1
        if not maj_tableau.VOIR:
            s.save()
        return False
    if i["en_brouillon"]:
        stats["attente"] += 1
        return False
    maj_tableau.titre(s, row)
    r = maj_tableau.demander(f"Le brouillon de relance n'est plus dans {maj_tableau.nom_messagerie()} et aucun envoi n'est trouvé. Qu'as-tu fait ?", {
        "1": "Relance envoyée (autrement, ou réécrite à la main)",
        "2": "Supprimée : la refaire au prochain lancement de relances.py",
        "3": "Ne plus relancer cette entreprise"})
    return maj_tableau._relance_repondue(s, row, r, stats)
