from pathlib import Path
from werkzeug.utils import secure_filename
import commun
import emplacements
import assistant


def etape_cv(fichier):
    """Fichier envoyé depuis le navigateur (werkzeug FileStorage) -> dossier des pièces jointes."""
    if fichier is None or not fichier.filename:
        return False, "Choisis un fichier."
    nom = secure_filename(fichier.filename) or "cv.pdf"
    if Path(nom).suffix.lower() not in assistant.EXTENSIONS_CV:
        return False, "Formats acceptés : PDF, DOC, DOCX, ODT."
    contenu = fichier.read(assistant.TAILLE_CV_MAX + 1)
    if len(contenu) > assistant.TAILLE_CV_MAX:
        return False, "Fichier trop gros (10 Mo maximum)."
    dossier = emplacements.dossier("pieces_jointes")
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / nom).write_bytes(contenu)
    pj = [p for p in commun.CFG.get("pieces_jointes") or [] if Path(p).name != nom] + [str(dossier / nom)]
    assistant._ecrire_alternance({"pieces_jointes": pj})
    return True, f"{nom} ajouté aux pièces jointes."
