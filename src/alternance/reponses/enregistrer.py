import commun
import emplacements
import json
import reponses as reponses_paquet


def enregistrer(lien, reponses):
    """Ajoute (ou remplace) des champs pour ce lien : réponses aux questions et/ou "lettre"."""
    if commun.ESSAI or not lien:
        return
    tout = reponses_paquet.lire()
    tout.setdefault(lien, {}).update(reponses)
    emplacements.ecrire_d_un_coup(reponses_paquet.FICHIER, json.dumps(tout, ensure_ascii=False, indent=1))
