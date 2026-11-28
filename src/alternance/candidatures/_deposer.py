import commun
import reponses
import candidatures


def _deposer(ol, o, statut, objet, corps):
    """Candidature par formulaire : la lettre est gardée à part (page « À postuler », postuler), sans brouillon ;
    sinon brouillon dans la messagerie, adressé au nom de l'entreprise si l'adresse reste à trouver."""
    if statut in (candidatures.LBA, candidatures.FORMULAIRE):
        reponses.enregistrer_lettre(o["lien"], corps.split("\n\n", 1)[1])
    else:
        # pas d'adresse trouvée : le nom de l'entreprise dans le champ « À » (adresse de remplacement en .invalid,
        # à remplacer par la vraie avant d'envoyer) pour savoir à qui le brouillon est destiné
        a = o.get("email") or candidatures.destinataire_a_trouver(o["entreprise"])
        ol.brouillon(a, objet, candidatures.texte_vers_html(corps), pieces=commun.pieces_jointes())
