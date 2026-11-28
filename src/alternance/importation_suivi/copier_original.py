import re
from datetime import datetime
import importation_suivi


def copier_original(nom, donnees):
    """Copie tel quel le fichier envoyé dans le dossier « imports » des données (jamais modifié ensuite : en cas de
    problème, c'est à lui qu'on revient). Renvoie son chemin."""
    import donnees as donnees_paquet
    dossier = donnees_paquet.chemin(importation_suivi.DOSSIER)
    dossier.mkdir(parents=True, exist_ok=True)
    propre = re.sub(r"[^\w.\- ]+", "_", str(nom or "tableau").replace("\\", "/").rsplit("/", 1)[-1]).strip() or "tableau"
    chemin = dossier / f"{datetime.now():%Y-%m-%d_%H%M%S}_{propre}"
    chemin.write_bytes(donnees)
    return chemin
