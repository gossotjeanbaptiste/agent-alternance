from datetime import date
import commun
import refus


def noter(ecartees):
    """Ajoute / met à jour les entreprises écartées : [{"Entreprise", "SIRET", "Code NAF", "Activité",
    "Adresse", "Site", "Recherche", "Raison"}]. La décision déjà prise est gardée.
    Rien n'est écrit en mode essai, ni si le fichier est ouvert dans Excel."""
    if commun.ESSAI or not ecartees:
        return
    tout = refus.lire()
    aujourd_hui = f"{date.today():%d/%m/%Y}"
    for e in ecartees:
        l = tout.get(refus.cle(e))
        if l is None:
            tout[refus.cle(e)] = {**{c: "" for c in refus.COLS}, **e, "Première fois": aujourd_hui,
                            "Dernière fois": aujourd_hui, "Passages": "1"}
        elif l["Dernière fois"] != aujourd_hui:  # compté une fois par jour (plusieurs villes, plusieurs lancements)
            l.update({**{k: v for k, v in e.items() if v}, "Dernière fois": aujourd_hui,
                      "Passages": str(int(l.get("Passages") or 0) + 1)})
    try:
        refus.ecrire(tout)
    except PermissionError:
        commun.say(f"   ⚠️ {refus.FICHIER.name} est ouvert (Excel ?) : liste des entreprises écartées non mise à jour")
