import json
import os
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
    chemin = sites_connus.fichier()
    provisoire = chemin.with_name(chemin.name + ".tmp")
    try:
        provisoire.write_text(json.dumps(tout, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(provisoire, chemin)       # remplacé d'un seul coup : jamais de fichier à moitié écrit
    except OSError as e:
        sites_connus.commun.say(f"   ⚠️ Sites déjà fouillés non enregistrés ({e})")
