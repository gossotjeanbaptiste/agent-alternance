import maj_code


def mettre_a_jour(appliquer=True):
    """Récupère les nouveautés de la branche (git pull --ff-only). Renvoie (relancer, message) :
    relancer est vrai quand du nouveau code a été récupéré (l'interface doit redémarrer pour le prendre)."""
    code, branche = maj_code._git("rev-parse", "--abbrev-ref", "HEAD")
    if code:
        return False, f"Mise à jour par git impossible : {branche or 'git introuvable'}."
    code, sortie = maj_code._git("fetch", "--quiet")
    if code:
        return False, f"Vérification impossible (git fetch : {sortie})."
    code, retard = maj_code._git("rev-list", "--count", "HEAD..@{u}")
    if code:
        return False, f"La branche {branche} ne suit aucune branche distante : mise à jour par git impossible."
    n = int(retard or 0)
    if not n:
        return False, f"LMAgent est à jour (branche {branche})."
    if not appliquer:
        return False, f"{n} nouveauté(s) disponible(s) sur la branche {branche}."
    code, modifies = maj_code._git("status", "--porcelain", "--untracked-files=no")
    if modifies:
        return False, (f"{n} nouveauté(s) sur la branche {branche}, mais des fichiers du code ont été modifiés "
                       "sur ce PC : mise à jour annulée (enregistre ou annule ces modifications avec git).")
    code, sortie = maj_code._git("pull", "--ff-only", "--quiet")
    if code:
        return False, f"Mise à jour annulée (git pull : {sortie})."
    return True, f"{n} nouveauté(s) récupérée(s) (branche {branche}) : l'interface redémarre."
