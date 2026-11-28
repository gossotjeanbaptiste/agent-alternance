import commun
import emplacements
import shutil
import assistant


def _copier_donnees(base):
    """Copie les fichiers personnels, l'export LinkedIn et les pièces jointes de l'installation trouvée dans base.
    Renvoie la liste de ce qui a été copié."""
    source_donnees = assistant._config_dans(base).parent
    dest = commun.donnees.DONNEES
    copies = []
    for nom in commun.donnees.PERSONNELS:
        if (source_donnees / nom).exists():
            shutil.copy2(source_donnees / nom, dest / nom)
            copies.append(nom)
    perso = assistant._perso(base)
    for sous in ("linkedin", "pieces_jointes"):
        if (perso / sous).is_dir():
            shutil.copytree(perso / sous, emplacements.dossier(sous), dirs_exist_ok=True)
            copies.append(sous + "/")
    return copies
