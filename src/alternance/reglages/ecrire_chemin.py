def ecrire_chemin(donnees, chemin, valeur):
    *parents, dernier = chemin.split(".")
    for cle in parents:
        donnees = donnees.setdefault(cle, {})
    donnees[dernier] = valeur
