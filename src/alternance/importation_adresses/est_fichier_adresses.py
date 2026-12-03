import importation_adresses


def est_fichier_adresses(nom, donnees):
    """Vrai si le fichier envoyé est un retour de « 🤖 Exporter pour une IA » (colonne « ligne » nommée ainsi et
    colonne email dans l'en-tête) : l'import d'un tableau de suivi (page Suivi) le traite alors comme un import
    d'adresses trouvées, au lieu d'ignorer toutes ses entreprises, déjà dans le tableau. « N° » ou « numéro » seuls
    ne suffisent pas : un vrai tableau de suivi peut en avoir un."""
    norm = importation_adresses.importation_suivi._norm_entete
    emails = {norm(n) for n in ["email", *importation_adresses.COLONNES["email"]]}
    try:
        lignes = importation_adresses.lire(nom, donnees)
    except ValueError:
        return False
    for entete in lignes[:importation_adresses.importation_suivi.LIGNES_ENTETE]:
        noms = {norm(str(x or "")) for x in entete}
        if noms & importation_adresses.LIGNE_EXPLICITE and noms & emails:
            return True
    return False
