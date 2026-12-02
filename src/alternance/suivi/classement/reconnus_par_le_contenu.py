import re
from suivi import classement


def reconnus_par_le_contenu(suivi, recus, ndr, statuts_actifs):
    """Mails reçus d'une adresse inconnue (perso, outil…) reconnus par leur contenu, la signature surtout :
    domaine, téléphone, ou nom + code postal / ville d'UNE SEULE candidature suivie. {id(mail): (ligne, preuves)}.
    Les mails venant du domaine d'une entreprise du tableau sont laissés aux règles d'adresse."""
    lignes = []
    for r in suivi.rows():
        statut = suivi.get(r, "Statut") or ""
        if (statut in statuts_actifs or statut in classement.HORS_MAIL) and not statut.startswith("Brouillon"):
            site = re.search(r"Site : (\S+)", str(suivi.get(r, "Notes") or ""))
            lignes.append((r[0].row, suivi.get(r, "Entreprise"), "; ".join(classement.adresses(suivi.get(r, "Email"))),
                           suivi.get(r, "Lieu"), suivi.get(r, "Téléphone"), site.group(1) if site else ""))
    # domaines de TOUTES les entreprises du tableau (une entreprise déjà refusée qui écrit ne compte pas pour une autre)
    domaines_tableau = {classement.domaine(a) for r in suivi.rows() for a in classement.adresses(suivi.get(r, "Email"))} \
        - set(classement.DOMAINES_PERSO) - {""}
    from suivi.ailleurs_lecture import _plateforme, nomme_l_entreprise   # (import ici : ailleurs_lecture importe ce module)
    res = {}
    for m in recus:
        if m in ndr or not classement.est_adresse(m["de"]) or classement.domaine(m["de"]) in domaines_tableau:
            continue
        if nomme_l_entreprise(m):                # l'objet nomme l'entreprise : lu par son format (ailleurs.py)
            continue
        corps = f"{m['sujet']}\n{m['corps']}"
        # nom dans l'objet : pas pour HelloWork, Indeed… (lus par leur format, qui distingue deux postes)
        sujet = "" if _plateforme(m["de"]) else m["sujet"]
        trouves = [(n, p) for n, ent, mail, lieu, tel, site in lignes
                   if (p := classement.preuves_dans_le_mail(corps, ent, mail, lieu, tel, site, sujet))]
        if len(trouves) == 1:                    # plusieurs candidatures possibles : dans le doute, aucune
            res[id(m)] = trouves[0]
    return res
