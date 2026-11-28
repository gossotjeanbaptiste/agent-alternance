from suivi import lecture


def etiqueter(ol):
    """Étiquette « Adresse à trouver » remise d'aplomb sur les brouillons (posée / retirée selon le destinataire)."""
    if not hasattr(ol, "etiqueter_brouillons"):
        return
    try:   # simple confort : ne doit jamais empêcher la suite de la routine (recherche…)
        ajoutes, retires = ol.etiqueter_brouillons()
    except Exception as e:
        lecture.say(f"   ⚠️ Étiquettes « {lecture.etiquette_a_trouver()} » non mises à jour ({e})")
        return
    if ajoutes or retires:
        lecture.say(f"   🏷️ Étiquette « {lecture.etiquette_a_trouver()} » : posée sur {ajoutes} brouillon(s), "
            f"retirée de {retires} (adresse renseignée)")
