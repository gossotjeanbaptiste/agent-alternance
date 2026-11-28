import commun
import json
import reponses as reponses_paquet


def enregistrer(lien, reponses):
    """Ajoute (ou remplace) des champs pour ce lien : réponses aux questions et/ou "lettre"."""
    if commun.ESSAI or not lien:
        return
    tout = reponses_paquet.lire()
    tout.setdefault(lien, {}).update(reponses)
    # écrit à côté puis remplace d'un seul coup : un arrêt en pleine écriture ne laisse pas un fichier coupé
    provisoire = reponses_paquet.FICHIER.with_name(reponses_paquet.FICHIER.name + ".enregistrement")
    provisoire.write_text(json.dumps(tout, ensure_ascii=False, indent=1), encoding="utf-8")
    import os
    os.replace(provisoire, reponses_paquet.FICHIER)
