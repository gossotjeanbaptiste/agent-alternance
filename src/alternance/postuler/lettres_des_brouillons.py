import re
import reponses
import postuler


def lettres_des_brouillons(lire_messagerie=True):
    """{lien pour postuler: texte de la lettre} depuis les brouillons « [À postuler…] »,
    et {adresse: texte} pour les candidatures par mail (clé = adresse du destinataire).
    lire_messagerie=False : seulement les lettres enregistrées (sans ouvrir la messagerie)."""
    from messagerie import ouvrir
    res = {}
    try:
        brouillons = ouvrir().textes_brouillons() if lire_messagerie else []
    except Exception:  # messagerie indisponible : on garde au moins les lettres enregistrées
        brouillons = []
    sans_destinataire = []   # candidatures « adresse à trouver » : brouillon sans adresse, retrouvé par le nom
    for sujet, corps, destinataires in brouillons:
        if not sujet.startswith("[À postuler"):
            for a in destinataires:
                if a:
                    res.setdefault(a.lower(), postuler.nettoyer(corps, garder_signature=True))
            if not any(destinataires):
                sans_destinataire.append((sujet, postuler.nettoyer(corps, garder_signature=True)))
            continue
        m = re.search(r"Lien pour postuler\s*:\s*(\S+)", corps)
        if m:
            res[m.group(1).strip()] = postuler.nettoyer(corps)
    res.update({lien: postuler.nettoyer(t) for lien, t in reponses.lettres().items()})  # lettres sans brouillon
    if sans_destinataire:
        res[postuler.SANS_DESTINATAIRE] = sans_destinataire
    return res
