import emplacements
import commun


def enregistrer_interdits(texte):
    """Écrit alternance/donnees/interdits.md ; relu à chaque mail écrit par le modèle. Renvoie (ok, message)."""
    try:
        emplacements.ecrire_d_un_coup(commun.INTERDITS, str(texte or "")[:20000].replace("\r\n", "\n"))
    except Exception as e:
        return False, f"Écriture impossible : {e}"
    n = commun.interdits().count("\n- ")
    return True, f"Enregistré : {n} interdiction(s) ajoutée(s) aux consignes des prochains mails."
