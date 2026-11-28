from datetime import date
import commun
import refus
import ecartees


def noter_candidatures_faites():
    """Les candidatures demandées dont la lettre a été écrite (entreprise arrivée dans le tableau de suivi)
    passent à « Candidature faite le … » : elles quittent la page. Renvoie le nombre de lignes mises à jour."""
    tout = refus.lire()
    demandees = {k: l for k, l in tout.items() if (l.get("Décision") or "").startswith(refus.DEMANDEE)}
    if not demandees:
        return 0
    try:
        noms, domaines, sirets = ecartees.Suivi(commun.chemin_tableau()).deja_vus()
    except Exception:
        return 0
    faites = [k for k, l in demandees.items()
              if ecartees.deja_contactee({"entreprise": l["Entreprise"], "lieu": l["Adresse"], "siret": l.get("SIRET") or ""},
                                noms, domaines, sirets)]
    for k in faites:
        tout[k]["Décision"] = f"{refus.FAITE} le {date.today():%d/%m/%Y}"
    if faites:
        try:
            refus.ecrire(tout)
        except PermissionError:   # fichier ouvert dans Excel : ce sera fait au prochain affichage
            return 0
    return len(faites)
