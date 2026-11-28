import maj_tableau


def appliquer_candidature(s, row, r, stats):
    if r == "1":
        d = maj_tableau.demander_date()
        s.set(row, "Statut", maj_tableau.MAIL)
        s.set(row, "Date envoi", d)
        s.set(row, "Dernière action", d)
        s.set(row, "Relance prévue", maj_tableau.date_relance(d))
    elif r == "2":
        canal = input("   Par quel canal ? (La Bonne Alternance / formulaire du site / LinkedIn / autre, "
                      "Entrée = La Bonne Alternance) > ").strip() or "La Bonne Alternance"
        d = maj_tableau.demander_date()
        s.set(row, "Statut", maj_tableau.statut_par_canal(canal))
        s.set(row, "Date envoi", d)
        s.set(row, "Dernière action", d)
        s.set(row, "Notes", f"Candidature via : {canal}. {s.get(row, 'Notes') or ''}".strip())
    elif r == "3":
        s.set(row, "Statut", "Abandonné")
        s.set(row, "Relance prévue", None)
    elif r == "4":
        maj_tableau.A_SUPPRIMER.append(row[0].row)  # supprimée à la fin (supprimer en cours décalerait les lignes)
        print("   Ligne retirée (à l'enregistrement final).")
    else:
        stats["passées"] += 1
        return
    stats["réponses"] += 1
