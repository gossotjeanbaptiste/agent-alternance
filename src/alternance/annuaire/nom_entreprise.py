def nom_entreprise(resultat, etablissement):
    """Nom sous lequel l'entreprise est connue : nom commercial ou enseigne de l'établissement, sinon raison
    sociale (les noms tout en majuscules passent en « Nom Propre »)."""
    enseignes = etablissement.get("liste_enseignes") or []
    nom = (etablissement.get("nom_commercial") or (enseignes[0] if enseignes else "")
           or resultat.get("nom_raison_sociale") or resultat.get("nom_complet") or "").strip()
    return nom.title() if nom.isupper() else nom
