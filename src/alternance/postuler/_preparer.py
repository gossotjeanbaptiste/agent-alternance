import postuler


def _preparer(nb):
    """Avant de commencer : signature (et conseils), lettres des brouillons, CV à joindre. Renvoie (signature, lettres)."""
    sig = postuler.signature()
    if not sig:
        print("⚠️ Pas de signature : remplis \"signature_formulaire\" dans config_alternance.json.")
    elif "linkedin" not in sig.lower():
        print("ℹ️ Ajoute le lien de ton profil LinkedIn dans \"signature_formulaire\" → \"linkedin\".")
    print("📬 Lecture des lettres (et des anciens brouillons)...")
    lettres = postuler.lettres_des_brouillons()
    cv = next((postuler.P(p) for p in postuler.CFG.get("pieces_jointes", []) if "cv" in postuler.P(p).name.lower()), None)
    print(f"\n{nb} candidature(s) à faire. Pour chacune : la page s'ouvre, la lettre est "
          "copiée, tu colles (Ctrl+V) et tu envoies.")
    if cv:
        print(f"CV à joindre si le formulaire le demande : {cv}")
    return sig, lettres
