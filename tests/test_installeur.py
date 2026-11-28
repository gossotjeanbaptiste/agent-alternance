"""Liste des modules de l'installeur (installeur/modules_du_code.py) : chaque fichier .py du code y est, sous le nom
par lequel le code l'importe. Un module oublié fait planter LMAgent.exe alors que tous les autres tests passent."""
import importlib.util
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def charger():
    spec = importlib.util.spec_from_file_location("modules_du_code", RACINE / "installeur" / "modules_du_code.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.modules_du_code(RACINE)


def test_chaque_module_retrouve_son_fichier():
    noms = charger()
    assert {"lmagent", "app", "commun", "rapport", "rapport.ia.lancer", "rapport.api.rediger"} <= set(noms)
    for nom in noms:
        spec = importlib.util.find_spec(nom)
        assert spec is not None and spec.origin, nom
        assert Path(spec.origin).resolve().is_relative_to(RACINE), f"{nom} pris ailleurs : {spec.origin}"


def test_le_spec_utilise_la_liste():
    spec = (RACINE / "installeur" / "LMAgent.spec").read_text(encoding="utf-8")
    assert "MODULES = modules_du_code(RACINE)" in spec and "hiddenimports=MODULES" in spec
