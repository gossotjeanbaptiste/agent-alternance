import commun


def enregistrer_interdits(texte):
    """Écrit alternance/donnees/interdits.md ; relu à chaque mail écrit par le modèle. Renvoie (ok, message)."""
    try:
        commun.INTERDITS.write_text(str(texte or "")[:20000].replace("\r\n", "\n"), encoding="utf-8")
    except Exception as e:
        return False, f"Écriture impossible : {e}"
    n = commun.interdits().count("\n- ")
    return True, f"Enregistré : {n} interdiction(s) ajoutée(s) aux consignes des prochains mails."
