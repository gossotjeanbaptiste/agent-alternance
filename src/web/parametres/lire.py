import commun
import parametres


def lire():
    s = commun.CFG.get("signature_formulaire") or {}
    return {cle: str(s.get(cle) or "") for cle, _, _ in parametres.CHAMPS}, str(commun.CFG.get("debut_signature") or "")
