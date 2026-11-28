import commun
import re
import reglages
import formulaire_lba


def champs(lettre, reponses):
    """Ce que le formulaire recevra (dictionnaire passé tel quel au JavaScript de remplissage)."""
    s = commun.CFG.get("signature_formulaire") or {}
    nom, prenom = formulaire_lba.nom_et_prenom(s.get("nom"))
    val = reglages.valeur
    return {"applicant_last_name": nom, "applicant_first_name": prenom,
            "applicant_email": str(s.get("email") or "").strip(),
            "applicant_phone": re.sub(r"[^\d+]", "", str(s.get("telephone") or "")),
            "applicant_message": str(lettre or "").strip(),
            "situation": formulaire_lba.SITUATIONS.get(val("la_bonne_alternance.situation")),
            "applicant_formation_description": str(val("la_bonne_alternance.formation") or "").strip()[:formulaire_lba.LIMITE_RECHERCHE],
            "applicant_rythm_description": str(val("la_bonne_alternance.rythme") or "").strip()[:formulaire_lba.LIMITE_RECHERCHE],
            "duree": str(val("la_bonne_alternance.duree_contrat") or "").strip(),
            "debut": [str(d).strip() for d in (val("la_bonne_alternance.debut_contrat") or []) if str(d).strip()],
            "reponses": {cle: str(texte or "").strip() for cle, texte in (reponses or {}).items() if cle != "lettre"}}
