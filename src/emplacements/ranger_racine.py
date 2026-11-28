from pathlib import Path
import shutil
import emplacements


def ranger_racine(source=None, base=None, journal=print):
    """Lancé depuis le code : range dans perso/ les fichiers personnels encore à la racine du projet.
    Rien n'est écrasé : un élément déjà présent dans perso/ reste à la racine (et c'est signalé).
    Renvoie la liste des éléments déplacés."""
    source, base = Path(source or emplacements.SOURCE), Path(base or emplacements.BASE)
    deplaces = []
    for nom in emplacements.ANCIENS:
        ancien, nouveau = source / nom, base / nom
        if not ancien.exists() or ancien.resolve() == nouveau.resolve():
            continue
        if nouveau.exists():
            journal(f"⚠️ {nom} existe à la fois à la racine du projet et dans perso/ : celui de la racine n'est pas déplacé")
            continue
        base.mkdir(parents=True, exist_ok=True)
        shutil.move(str(ancien), str(nouveau))
        deplaces.append(nom)
    if deplaces:
        journal(f"📁 Fichiers personnels rangés dans {base} : {', '.join(deplaces)}")
    return deplaces
