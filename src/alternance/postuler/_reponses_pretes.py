import reponses
import postuler


def _reponses_pretes(s, row, deja):
    """Réponses aux questions du formulaire (écrites par le modèle si besoin) : [(titre, texte)], [] sinon."""
    try:
        rep = reponses.en_liste(postuler.reponses_de(s, row, deja)) if postuler.questions(s, row) else []
    except Exception as e:
        rep = []
        print(f"   ⚠️ Réponses du formulaire non écrites ({e}).")
    if rep:
        print("   Réponses du formulaire prêtes : touches 1 (motivations), 2 (missions), 3 (expériences).")
    return rep
