import re
import importation_adresses


def trouvees(lignes):
    """Lignes du fichier -> adresses trouvées : [{"ligne": int ou None, "entreprise", "email", "page", "envoye"}],
    seulement les lignes où une adresse est écrite. L'en-tête est cherché dans les premières lignes : il faut une
    colonne email et une colonne ligne ou entreprise. Lève ValueError sinon."""
    imp = importation_adresses.importation_suivi
    for n, entete in enumerate(lignes[:imp.LIGNES_ENTETE]):
        cols = importation_adresses._colonnes([str(x or "") for x in entete])
        if "email" in cols and ("ligne" in cols or "entreprise" in cols):
            break
    else:
        raise ValueError("colonnes introuvables : il faut au moins une colonne « email » (ou « email trouvé ») "
                         "et une colonne « ligne » ou « entreprise »")
    res = []
    for valeurs in lignes[n + 1:]:
        v = {c: str(imp._valeur(valeurs[i]) if i < len(valeurs) else "") for c, i in cols.items()}
        if not v.get("email") or "@" not in v["email"]:
            continue                    # rien trouvé pour cette entreprise
        numero = re.fullmatch(r"\s*(\d+)(?:\.0)?\s*", v.get("ligne", ""))
        res.append({"ligne": int(numero.group(1)) if numero else None, "entreprise": v.get("entreprise", ""),
                    "email": v["email"], "page": v.get("page", ""),
                    "envoye": importation_adresses._envoye(v.get("envoye", ""))})
    return res
