from datetime import date
import importation_suivi


def _ligne_lmagent(entete, cols, valeurs):
    """Une ligne de l'autre tableau -> ligne de LMAgent ({colonne: valeur}), ou None sans nom d'entreprise.
    Ce qui n'a pas de place (colonne inconnue, statut ou date illisibles) est ajouté à Notes, rien n'est perdu."""
    v = [importation_suivi._valeur(x) for x in valeurs]
    ligne, notes = {}, []
    for i, x in enumerate(v):
        if x == "":
            continue
        col = cols.get(i)
        if col in importation_suivi.DATES:
            d = importation_suivi._date(x)
            ligne[col] = d if d else ""
            if not d:
                notes.append(f"{col} : {x}")
        elif col:
            ligne[col] = x if isinstance(x, str) else str(x)
        else:
            notes.append(f"{entete[i] if i < len(entete) and entete[i] else f'Colonne {i + 1}'} : {x}")
    if not ligne.get("Entreprise"):
        return None
    statut, tel_quel = importation_suivi.statut_lmagent(ligne.get("Statut", ""), ligne.get("Source", ""))
    if not tel_quel:
        notes.insert(0, f"Statut d'origine : {ligne['Statut']}")
    ligne["Statut"] = statut
    ligne["Nb relances"] = int(ligne["Nb relances"]) if str(ligne.get("Nb relances", "")).isdigit() else 0
    ligne["Notes"] = " | ".join(([ligne["Notes"]] if ligne.get("Notes") else []) + notes)
    ligne.setdefault("Date ajout", date.today())
    ligne["Source"] = ligne.get("Source") or "Import d'un tableau"
    return ligne
