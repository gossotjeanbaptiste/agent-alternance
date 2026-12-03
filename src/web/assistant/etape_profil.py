import emplacements
import commun
import assistant


def etape_profil(d):
    texte = str(d.get("profil") or "").strip()
    if len(texte) < 50:
        return False, "Profil trop court : décris ta formation, le poste visé, tes projets (c'est ce qui guide le modèle)."
    sig = d.get("signature") or {}
    sig = {k: str(sig.get(k) or "").strip()[:300] for k in ("nom", "titre", "telephone", "email", "linkedin",
                                                           "portfolio", "github")}
    if not sig["nom"]:
        return False, "Indique ton nom (signature)."
    emplacements.ecrire_d_un_coup(commun.donnees.chemin("profil.md"), texte + "\n")
    domaines = [x.strip().lower() for x in str(d.get("domaines") or "").splitlines() if x.strip()]
    assistant._ecrire_alternance({"signature_formulaire": sig, "debut_signature": sig["nom"], "domaines_ignores": domaines})
    return True, "Profil et signature enregistrés."
