from pathlib import Path
import commun
import reglages
import formulaire_lba


def cv_du_formulaire():
    """(CV à joindre ou None, remarque ou "") : le fichier du réglage (chemin, ou nom dans pieces_jointes/),
    sinon le CV des pièces jointes des candidatures."""
    voulu = str(reglages.valeur("la_bonne_alternance.cv") or "").strip()
    if voulu:
        p = commun.P(voulu)
        if not p.is_file():
            p = commun.donnees.emplacements.dossier("pieces_jointes") / Path(voulu).name
        if formulaire_lba._cv_valide(p):
            return p, ""
        remarque = f"le CV des paramètres ({voulu}) est introuvable, trop gros (3 Mo au plus) ou pas en PDF / Word"
        return formulaire_lba.choisir_cv(commun.pieces_jointes()), remarque
    return formulaire_lba.choisir_cv(commun.pieces_jointes()), ""
