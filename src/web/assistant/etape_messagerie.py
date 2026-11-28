import commun
import assistant


def etape_messagerie(d):
    typ = str(d.get("type") or "outlook")
    if typ not in ("outlook", "imap"):
        return False, "Messagerie inconnue."
    modifs = {"messagerie.type": typ}
    if typ == "imap":
        adresse = str(d.get("adresse") or "").strip()
        mdp = str(d.get("mot_de_passe_app") or "").strip()
        if "@" not in adresse:
            return False, "Indique ton adresse mail."
        if not mdp and not ((commun.CFG.get("messagerie") or {}).get("imap") or {}).get("mot_de_passe_app"):
            return False, "Indique le mot de passe d'application (Gmail : myaccount.google.com/apppasswords)."
        modifs.update({"messagerie.imap.serveur": str(d.get("serveur") or "imap.gmail.com").strip(),
                       "messagerie.imap.port": 993, "messagerie.imap.adresse": adresse})
        if mdp:
            modifs["messagerie.imap.mot_de_passe_app"] = mdp
    assistant._ecrire_alternance(modifs)
    return True, "Messagerie enregistrée."
