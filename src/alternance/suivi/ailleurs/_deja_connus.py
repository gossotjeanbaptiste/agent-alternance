from suivi import ailleurs


def _deja_connus(p):
    """(adresses, domaines ignorés) : adresses et domaines des entreprises du tableau, dont les mails relèvent du
    rattachement habituel (reponses.py), même quand il les écarte (mail d'avant l'envoi, domaine partagé…) ;
    domaines de l'école : jamais."""
    adresses = {a for r in p.suivi.rows() for a in ailleurs.adresses_cellule(p.suivi.get(r, "Email"))}
    ignores = ({ailleurs.domaine(a) for a in adresses} - set(ailleurs.DOMAINES_PERSO)) | set(ailleurs.CFG.get("domaines_ignores", []))
    return adresses, ignores
