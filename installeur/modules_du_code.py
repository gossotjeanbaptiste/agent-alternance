"""Tous les modules Python du code, nommés comme le code les importe (PyInstaller ne les trouve pas tout seul :
ils sont chargés par sys.path). Utilisé par LMAgent.spec et vérifié par tests/test_installeur.py."""
from pathlib import Path

# racines ajoutées à sys.path par le code (src/lmagent/) ; un fichier est nommé d'après la plus profonde qui le contient
# (src/web/app/__init__.py -> « app », src/agent/serveur/ -> « agent.serveur ») ; src/__main__.py (python src) est le
# point d'entrée de l'exe, pas un module ; le lanceur lmagent.py de la racine n'y va pas
RACINES = ["src/alternance", "src/web", "src"]


def modules_du_code(racine):
    """Noms importables de chaque fichier .py du code (« rapport.ia.lancer », « commun », « app », « lmagent »), triés."""
    racine = Path(racine)
    bases = [racine / d for d in RACINES]
    noms = set()
    for f in (racine / "src").rglob("*.py"):
        if "__pycache__" in f.parts:
            continue
        base = next(b for b in bases if f.is_relative_to(b))      # la plus profonde (RACINES va de la plus profonde)
        parties = list(f.relative_to(base).with_suffix("").parts)
        if parties[-1] == "__init__":
            parties.pop()
        if parties and parties != ["__main__"]:
            noms.add(".".join(parties))
    return sorted(noms)
