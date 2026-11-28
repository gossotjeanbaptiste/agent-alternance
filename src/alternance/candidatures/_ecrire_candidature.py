import candidatures


def _ecrire_candidature(suivi, ol, o):
    """Rédige la candidature de l'entreprise o, la dépose (brouillon ou lettre à postuler) et l'ajoute au tableau."""
    try:
        objet, corps = candidatures.rediger_candidature(o)
    except Exception as e:
        candidatures.say(f"   ⚠️ {o['entreprise']} : rédaction impossible ({e})")
        return
    notes = candidatures._notes(o)
    statut, objet, corps = candidatures._statut(o, objet, corps, notes)
    candidatures._deposer(ol, o, statut, objet, corps)
    candidatures._reponses_formulaire(o, statut)
    candidatures._ajouter_au_tableau(suivi, o, statut, notes)
    quoi = "lettre prête, à postuler sur la page « À postuler »" if statut in (candidatures.LBA, candidatures.FORMULAIRE) else "candidature en brouillon"
    candidatures.say(f"   📝 {o['entreprise']} : {quoi} ({statut})")
