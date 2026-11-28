import commun
import reponses_lba


def _ecrire_tout(s, a_faire, deja):
    """Écrit la lettre et / ou les réponses qui manquent pour chaque candidature [(ligne, manque)].
    Une entreprise en échec n'arrête pas les suivantes. Renvoie (faites, erreurs)."""
    import postuler
    faites = erreurs = 0
    for i, (r, manque) in enumerate(a_faire, 1):
        ent = s.get(r, "Entreprise")
        reponses_lba.say(f"   [{i}/{len(a_faire)}] {ent} : {' et '.join(manque)}…")
        commun.etape("Réponses La Bonne Alternance", ent, i, len(a_faire))
        try:
            if "la lettre" in manque:
                postuler.ecrire_lettre(s, r)
            if "les réponses" in manque:
                postuler.reponses_de(s, r, deja)
            faites += 1
        except Exception as e:      # une entreprise en échec n'arrête pas les suivantes
            erreurs += 1
            reponses_lba.say(f"   ⚠️ {ent} : non écrit ({e})")
    return faites, erreurs
