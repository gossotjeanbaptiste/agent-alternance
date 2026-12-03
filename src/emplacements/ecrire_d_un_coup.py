import os
from pathlib import Path


def ecrire_d_un_coup(chemin, texte):
    """Écrit le texte à côté puis remplace le fichier d'un seul coup : une coupure ou un plantage en pleine écriture
    laisse l'ancien fichier intact (réglages, compte de l'interface, réponses…), jamais un fichier à moitié écrit."""
    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    provisoire = chemin.with_name(f"{chemin.name}.{os.getpid()}.enregistrement")
    try:
        provisoire.write_text(texte, encoding="utf-8")
        os.replace(provisoire, chemin)
    finally:
        provisoire.unlink(missing_ok=True)
