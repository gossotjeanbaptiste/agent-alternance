import reponses
import postuler


def reponses_de(s, row, deja):
    """Réponses du formulaire pour cette ligne ; écrites par le modèle si elles manquent."""
    lien = (s.get(row, "Lien") or "").strip()
    if reponses.a_des_reponses(deja.get(lien)):
        return deja[lien]
    postuler.preparer_modele()
    o = {"entreprise": s.get(row, "Entreprise"), "poste": s.get(row, "Poste"), "lieu": s.get(row, "Lieu"),
         "infos": reponses.infos_du_tableau(s.get(row, "Notes"))}
    r = reponses.rediger_reponses(o)
    reponses.enregistrer(lien, r)
    deja.setdefault(lien, {}).update(r)
    return deja[lien]
