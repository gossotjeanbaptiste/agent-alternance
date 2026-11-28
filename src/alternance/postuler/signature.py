import postuler


# --- Lettre ----------------------------------------------------------------------------
def signature():
    """Signature texte pour les formulaires (config_alternance.json → "signature_formulaire")."""
    s = postuler.CFG.get("signature_formulaire") or {}
    lignes = [s.get("nom"), s.get("titre"), s.get("telephone"), s.get("email")]
    for etiquette, cle in (("LinkedIn", "linkedin"), ("Portfolio", "portfolio"), ("GitHub", "github")):
        if s.get(cle):
            lignes.append(f"{etiquette} : {s[cle]}")
    return "\n".join(l for l in lignes if l)
