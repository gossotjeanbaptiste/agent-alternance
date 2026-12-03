import emplacements
import json
from datetime import date
import sites_connus


def noter(o, jours):
    """Garde le résultat de la recherche de site de l'entreprise o (site, adresse, formulaire, même vides) ;
    les entrées plus vieilles que jours jours sont oubliées. Rien en mode essai ni si jours = 0."""
    k = sites_connus.cle(o)
    if sites_connus.commun.ESSAI or not k or jours <= 0:
        return
    tout = sites_connus.recents(sites_connus.lire(), jours)
    tout[k] = {"date": date.today().isoformat(), **{c: o.get(c) or "" for c in sites_connus.CHAMPS}}
    try:
        emplacements.ecrire_d_un_coup(sites_connus.fichier(), json.dumps(tout, ensure_ascii=False, indent=1))
    except OSError as e:
        sites_connus.commun.say(f"   ⚠️ Sites déjà fouillés non enregistrés ({e})")
