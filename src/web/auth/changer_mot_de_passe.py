from werkzeug.security import check_password_hash
from werkzeug.security import generate_password_hash
import secrets
import auth


def changer_mot_de_passe(actuel, nouveau, confirmation):
    """Renvoie (ok, message). Change aussi la clé secrète : les autres sessions sont déconnectées."""
    d = auth._lire()
    if not d.get("mot_de_passe") or not check_password_hash(d["mot_de_passe"], actuel or ""):
        return False, "Mot de passe actuel incorrect."
    erreur = auth._verifier_nouveau(d["identifiant"], nouveau or "", confirmation or "")
    if erreur:
        return False, erreur
    d.update(mot_de_passe=generate_password_hash(nouveau), cle=secrets.token_hex(32))
    auth._ecrire(d)
    return True, "Mot de passe changé."
