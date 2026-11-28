from pathlib import Path
import re
import formulaire_lba


def choisir_cv(chemins):
    """Le CV parmi les pièces jointes : PDF ou Word de moins de 3 Mo, celui dont le nom contient « cv » d'abord."""
    ok = [Path(c) for c in chemins if formulaire_lba._cv_valide(Path(c))]
    ok.sort(key=lambda p: (not re.search(r"(^|[^a-z])cv([^a-z]|$)", p.stem.lower()), p.suffix.lower() != ".pdf"))
    return ok[0] if ok else None
