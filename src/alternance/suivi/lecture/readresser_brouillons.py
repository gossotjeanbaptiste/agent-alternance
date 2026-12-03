from suivi import lecture


def readresser_brouillons(suivi, ol, relancer=True):
    """Routine Relances : brouillons encore adressés à « (adresse à trouver) » réadressés à l'adresse trouvée depuis
    (notée dans le tableau, statut « Brouillon »). relancer=False (« Mails reçus », lecture seule) : rien. Ne doit
    jamais empêcher la suite de la routine."""
    if not relancer:
        return
    import readressage
    try:
        faites, erreurs = readressage.readresser(ol, readressage.paires(suivi))
    except Exception as e:
        lecture.say(f"   ⚠️ Brouillons « adresse à trouver » non réadressés ({e})")
        return
    if faites:
        lecture.say(f"   ✉️ {len(faites)} brouillon(s) réadressé(s) à l'adresse trouvée : {', '.join(faites)}")
    for e in erreurs:
        lecture.say(f"   ⚠️ Brouillon non réadressé ({e})")
