import maj_tableau


def _sans_adresse(s, row, stats):
    """Candidature sans adresse / à faire sur La Bonne Alternance. Vrai s'il faut enregistrer."""
    maj_tableau.titre(s, row)
    if s.get(row, "Lien"):
        print(f"   Lien : {s.get(row, 'Lien')}")
    r = maj_tableau.demander("Où en est cette candidature ?", {
        "1": "Envoyée par mail (je saisis l'adresse)",
        "2": "Postulé sur le site / La Bonne Alternance / autre canal",
        "3": "Abandonné, je ne postule pas",
        "4": "Retirer du tableau (la recherche pourra la reproposer)",
        "5": "J'ai trouvé l'adresse mais pas encore envoyé"})
    if r in ("1", "5"):
        adr = maj_tableau.joindre(maj_tableau.adresses(input("   Adresse(s) mail (séparées par ;) > ")))
        if adr:
            s.set(row, "Email", adr)
            if r == "5":
                s.set(row, "Statut", "Brouillon")
                print(f"   Adresse enregistrée. Mets-la dans le brouillon ({maj_tableau.nom_messagerie()}) puis envoie-le.")
                return False
        else:
            print("   Adresse invalide, ligne inchangée.")
            stats["passées"] += 1
            return False
    maj_tableau.appliquer_candidature(s, row, r if r != "5" else "", stats)
    return True
