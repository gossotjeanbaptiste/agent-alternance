import rapprochement


def correspond(expediteur, adresse, domaine_propre, distinctifs):
    """Vrai si le mail de expediteur répond à la candidature dont l'adresse du tableau est adresse.
    domaine_propre : le domaine de cette adresse n'appartient qu'à cette entreprise dans le tableau.
    distinctifs : mots distinctifs du nom de l'entreprise (mots_distinctifs)."""
    de = str(expediteur or "").strip().lower()
    if "@" not in de:
        return False
    adresse = str(adresse or "").strip().lower()
    if adresse and de == adresse:                                       # 1. même adresse
        return True
    dom_de = de.split("@")[-1]
    dom = rapprochement.domaine(adresse) if adresse else ""
    if dom and domaine_propre and dom not in rapprochement.DOMAINES_PERSO:
        if dom_de == dom:                                               # 2. même domaine
            return True
        base = dom.rsplit(".", 1)[0]          # comptanova.com -> comptanova ; forgeval-dev.fr -> forgeval-dev
        if len(base.replace("-", "")) >= 5 and base in dom_de.split(".")[:-1]:
            return True                                                 # 3. outil à son nom (….on.crisp.email)
    local = de.split("@")[0]
    return any(m in local for m in distinctifs)                         # 4. mot distinctif dans l'adresse
