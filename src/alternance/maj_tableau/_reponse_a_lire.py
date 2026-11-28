from datetime import date
import maj_tableau


def _reponse_a_lire(s, row, stats):
    """Réponse que le modèle n'a pas pu classer : tu dis ce que c'était. Vrai s'il faut enregistrer."""
    maj_tableau.titre(s, row)
    print(f"   Réponse : {s.get(row, 'Dernière réponse') or '(pas de résumé)'}")
    r = maj_tableau.demander("C'était quoi, cette réponse ?", {
        "1": "Entretien proposé", "2": "Demande de disponibilités", "3": "Réponse positive", "4": "Refus",
        "5": "Accepté !", "6": "Rien de décisif : continuer le suivi (relances)"})
    nouveaux = {"1": "Entretien", "2": "Demande de disponibilités", "3": "Réponse positive", "4": "Refus", "5": "Accepté"}
    if r in nouveaux:
        s.set(row, "Statut", nouveaux[r])
        s.set(row, "Relance prévue", None)
    elif r == "6":
        s.set(row, "Statut", maj_tableau.MAIL if not int(s.get(row, "Nb relances") or 0) else "Relancé")
        base = maj_tableau.as_date(s.get(row, "Dernière action")) or date.today()
        s.set(row, "Relance prévue", maj_tableau.date_relance(max(base, date.today())))
    else:
        stats["passées"] += 1
        return False
    stats["réponses"] += 1
    return True
