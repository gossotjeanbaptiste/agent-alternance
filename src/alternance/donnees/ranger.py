import donnees as donnees_paquet


def ranger(alternance=None, donnees=None):
    """Déplace les fichiers personnels de l'ancien emplacement (alternance/) vers alternance/donnees/."""
    if donnees_paquet.AUTRE and alternance is None:
        donnees_paquet.DONNEES.mkdir(parents=True, exist_ok=True)
        return  # dossier de données imposé (tests) : on ne touche à rien d'autre
    alternance, donnees = alternance or donnees_paquet.ALTERNANCE, donnees or donnees_paquet.DONNEES
    donnees.mkdir(exist_ok=True)
    for nom in donnees_paquet.PERSONNELS:
        ancien, nouveau = alternance / nom, donnees / nom
        if ancien.exists() and not nouveau.exists():
            try:
                ancien.rename(nouveau)
                print(f"   📁 {nom} rangé dans alternance/donnees/")
            except OSError:
                print(f"   ⚠️ {nom} est ouvert (Excel ?) : laissé dans alternance/, rangé au prochain lancement")
        elif ancien.exists() and nouveau.exists():
            # ex. une interface lancée avant le rangement a réécrit l'ancien fichier
            print(f"   ⚠️ {nom} existe en double : alternance/donnees/{nom} est utilisé, "
                  f"alternance/{nom} est ignoré (compare-les puis supprime l'ancien)")
    donnees_paquet._corriger_chemin_tableau(alternance, donnees)
