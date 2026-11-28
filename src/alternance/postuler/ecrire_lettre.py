import reponses
import postuler


def ecrire_lettre(s, row):
    """Pas de brouillon : le modèle écrit la lettre (tour, sinon ce PC)."""
    from candidatures import rediger_candidature
    postuler.preparer_modele()
    o = {"entreprise": s.get(row, "Entreprise"), "poste": s.get(row, "Poste"), "lieu": s.get(row, "Lieu"),
         "contact": "", "email": "", "infos": reponses.infos_du_tableau(s.get(row, "Notes"))}
    _, corps = rediger_candidature(o)
    lettre = postuler.nettoyer(corps)
    reponses.enregistrer_lettre((s.get(row, "Lien") or "").strip(), lettre)
    return lettre
