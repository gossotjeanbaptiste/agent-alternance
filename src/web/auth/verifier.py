from werkzeug.security import check_password_hash
import secrets
import auth


def verifier(ident, mdp):
    """Renvoie (ok, message). Freine les essais répétés."""
    reste = auth.attente_restante()
    if reste:
        return False, f"Trop d'essais : réessaie dans {reste} s."
    d = auth._lire()
    ok = (bool(d.get("mot_de_passe")) and secrets.compare_digest((ident or "").strip(), d.get("identifiant", ""))
          and check_password_hash(d["mot_de_passe"], mdp or ""))
    if ok:
        auth.ECHECS.update(nb=0, jusqua=0.0)
        return True, "Connecté."
    auth.ECHECS["nb"] += 1
    if auth.ECHECS["nb"] >= auth.ESSAIS_LIBRES:
        # doublé à chaque échec, plafonné à ~8 h (sinon le calcul finit par dépasser la taille d'un nombre décimal)
        auth.ECHECS["jusqua"] = auth.time.time() + 30 * 2 ** min(auth.ECHECS["nb"] - auth.ESSAIS_LIBRES, 10)
    return False, "Identifiant ou mot de passe incorrect."
