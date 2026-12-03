import emplacements
import commun
import json
import lettres
import parametres


def enregistrer(signature, debut, ajouter=None):
    """Écrit la signature dans la config ; renvoie (ok, message)."""
    propre = {cle: str(signature.get(cle) or "").strip()[:300] for cle, _, _ in parametres.CHAMPS}
    try:
        cfg = json.loads(parametres.FICHIER.read_text(encoding="utf-8"))  # relu : on ne touche qu'à ces deux réglages
    except Exception as e:
        return False, f"Lecture de config_alternance.json impossible : {e}"
    cfg["signature_formulaire"] = propre
    cfg["debut_signature"] = str(debut or "").strip()[:200]
    if ajouter is not None:
        cfg["ajouter_signature"] = bool(ajouter)
    try:
        emplacements.ecrire_d_un_coup(parametres.FICHIER, json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
    except Exception as e:
        return False, f"Écriture impossible : {e}"
    commun.CFG["signature_formulaire"] = propre          # pris en compte tout de suite
    commun.CFG["debut_signature"] = cfg["debut_signature"]
    if ajouter is not None:
        commun.CFG["ajouter_signature"] = bool(ajouter)
    lettres.CACHE["quand"] = 0                           # la page « À postuler » relira la signature
    return True, "Signature enregistrée."
