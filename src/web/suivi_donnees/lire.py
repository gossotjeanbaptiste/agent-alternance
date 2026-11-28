import commun
import suivi_donnees


def lire():
    """Toutes les lignes du tableau, sous forme de dictionnaires (avec leur numéro de ligne Excel)."""
    s = suivi_donnees.Suivi(commun.chemin_tableau())
    lignes = []
    for r in s.rows():
        d = {c: s.get(r, c) for c in s.h}
        d["_ligne"] = r[0].row
        for c in suivi_donnees.COLONNES_DATES:
            d[c] = suivi_donnees.as_date(d.get(c))
        lignes.append(d)
    return lignes
