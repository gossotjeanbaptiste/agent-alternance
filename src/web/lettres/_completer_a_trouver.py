import lettres


def _completer_a_trouver(l, brouillons):
    """Carte « adresse à trouver » : liens de recherche, bouton La Bonne Alternance, lettre du brouillon (adressé à
    « Entreprise (adresse à trouver) » <a-trouver@….invalid> ; avant : sans destinataire, retrouvé par le nom)."""
    from mails import adresse_a_trouver
    from postuler import SANS_DESTINATAIRE
    l["_lba"] = l["_mail"] = l["_questions"] = False
    l["_formulaire"], l["_reponses"] = "", []
    l["_site"], l["_recherche"] = lettres.site_ou_recherche(l)
    l["_contact"] = lettres.recherche_contact(l)
    import vers_lba   # bouton « Postuler par La Bonne Alternance » : fiche connue, ou cherchée au clic
    l["_fiche_lba"] = vers_lba.fiche_lba(l.get("Lien"))
    l["_vers_lba"] = vers_lba.possible(l)
    l["_a_trouver_adresse"] = adresse_a_trouver(l.get("Entreprise"))
    l["_lettre"] = (brouillons.get(l["_a_trouver_adresse"])
                    or lettres.lettre_sans_destinataire(l.get("Entreprise"), brouillons.get(SANS_DESTINATAIRE) or []))
