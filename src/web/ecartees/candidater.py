from datetime import date
import commun
import refus
import ecartees


def candidater(identifiant):
    """Ajoute l'entreprise à la feuille « À contacter » du tableau (traitée en premier à la prochaine recherche)
    et note la décision. Renvoie (ok, message)."""
    if ecartees.routines.en_cours():
        return False, "Une routine est en cours : attends qu'elle se termine pour modifier le tableau."
    l = refus.lire().get(identifiant)
    if l is None:
        return False, "Entreprise introuvable dans la liste (elle a changé) : recharge la page."
    s = ecartees.Suivi(commun.chemin_tableau())
    # même nom mais autre ville = autre établissement : accepté (SIRET ou même nom + même ville = doublon)
    o = {"entreprise": l["Entreprise"], "lieu": l["Adresse"], "siret": l.get("SIRET") or ""}
    if ecartees.deja_contactee(o, *s.deja_vus()):
        return False, f"{l['Entreprise']} ({l['Adresse'] or 'adresse inconnue'}) est déjà dans le tableau de suivi."
    entetes = ecartees._entetes_a_contacter(s)
    if ecartees._deja_a_contacter(s, entetes, ecartees.norm(l["Entreprise"]), ecartees.cle_lieu(l["Adresse"])):
        return False, f"{l['Entreprise']} ({l['Adresse'] or 'adresse inconnue'}) est déjà dans la feuille « À contacter »."
    ecartees._ecrire_a_contacter(s, entetes, l)
    s.mise_en_forme()
    try:
        s.enregistrer_sur()
    except PermissionError:
        return False, "Le tableau est ouvert dans Excel : ferme-le puis réessaie."
    ok, message = refus.decider(identifiant, f"{refus.DEMANDEE} le {date.today():%d/%m/%Y}")
    if not ok:
        return False, f"Ajoutée à « À contacter », mais décision non notée : {message}"
    return True, (f"{l['Entreprise']} ajoutée à la feuille « À contacter » : sa candidature sera écrite "
                  "à la prochaine recherche de nouvelles entreprises.")
