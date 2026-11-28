import reglages
import reglages_web


def _appliquer(valeurs, donnees):
    """Applique les valeurs du formulaire aux configs lues (donnees, modifiées sur place).
    Renvoie (erreurs, changes) : messages d'erreur, nombre de réglages changés par fichier."""
    erreurs, changes = [], {f: 0 for f in reglages_web.FICHIERS}
    for cle, brut in valeurs.items():
        fichier, _, chemin = cle.partition("|")
        r = reglages.PAR_CHEMIN.get((fichier, chemin))
        if not r:
            continue
        if r["type"] == "secret" and not str(brut or "").strip():
            continue  # vide : on garde le secret actuel
        actuel = reglages.lire_chemin(donnees[fichier], chemin)
        try:
            v = reglages_web._convertir(r, brut, actuel)
        except (ValueError, TypeError) as e:
            erreurs.append(f"« {r['libelle']} » : {e}")
            continue
        if v != reglages.lire_chemin(donnees[fichier], chemin, r["defaut"]) or (actuel is None and v != r["defaut"]):
            reglages.ecrire_chemin(donnees[fichier], chemin, v)
            changes[fichier] += 1
    return erreurs, changes
