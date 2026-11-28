from suivi import ailleurs


def _ajouter(p, m, lu):
    if lu.type == "echec":
        return                                    # candidature pas partie : rien à suivre
    if not ailleurs.informatique(lu.poste):
        ailleurs.say(f"   ⏭️  {lu.entreprise} ({lu.plateforme}) : « {lu.poste} » n'est pas un poste en informatique, pas ajouté")
        return
    jour = m["date"].date()
    statut = ailleurs.CANAL.get(lu.plateforme, ailleurs.C_AUTRE) if lu.type == "automatique" else ailleurs.STATUT_DU_TYPE.get(lu.type, "Réponse à lire")
    p.suivi.add(**{"Date ajout": jour, "Entreprise": lu.entreprise, "Poste": lu.poste, "Lieu": lu.lieu,
                   "Source": lu.plateforme, "Statut": statut, "Date envoi": jour, "Dernière action": jour,
                   "Dernière réponse": ailleurs._derniere_reponse(m, lu),
                   "Notes": f"Ajoutée d'après le mail « {m['sujet'].strip()} » du {jour:%d/%m/%Y} "
                            "(candidature faite en dehors de LM Agent)."})
    ailleurs.say(f"   ➕ {lu.entreprise}{f' — {lu.poste}' if lu.poste else ''} ({lu.plateforme}) : ajoutée au tableau, « {statut} »")
    p.bilan["candidature(s) faite(s) ailleurs ajoutée(s)"] += 1
