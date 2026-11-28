from werkzeug.security import generate_password_hash
import secrets
import auth


def creer_compte(ident, mdp, confirmation):
    """Premier lancement seulement. Renvoie (ok, message)."""
    if auth.compte_existe():
        return False, "Un compte existe déjà."
    ident = (ident or "").strip()
    erreur = auth._verifier_nouveau(ident, mdp or "", confirmation or "")
    if erreur:
        return False, erreur
    d = auth._lire()
    d.update(identifiant=ident, mot_de_passe=generate_password_hash(mdp), cle=d.get("cle") or secrets.token_hex(32))
    auth._ecrire(d)
    return True, "Compte créé."
