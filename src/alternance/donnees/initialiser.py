import emplacements
import donnees as donnees_paquet


def initialiser(donnees=None):
    """Installation neuve : crée la config, le profil et le contre-prompt à partir des modèles d'exemple
    (l'assistant de premier lancement les remplit ensuite). Ne remplace jamais un fichier existant."""
    import shutil
    donnees = donnees or donnees_paquet.DONNEES
    donnees.mkdir(parents=True, exist_ok=True)
    crees = []
    for nom, modele in donnees_paquet.A_CREER.items():
        cible, source = donnees / nom, emplacements.modeles() / modele
        if not cible.exists() and source.exists():
            shutil.copy(source, cible)
            crees.append(nom)
    return crees
