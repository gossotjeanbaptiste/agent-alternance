"""Règle de structure des dossiers déjà refaits (« une fonction par fichier ») : un fichier = une fonction ou une
classe, nommée comme le fichier (une classe en minuscules séparées par « _ » : Suivi → suivi.py, MailImap →
mail_imap.py) ; rien de défini dans les __init__.py (constantes, état et ré-exports seulement) ;
fonctions de 30 lignes au plus ; jamais de « global ». Ajouter chaque dossier refait à REFAITS.
Tout src/ est vérifié. Seuls les __init__.py, les __main__.py et les fichiers de SANS_FONCTION ne définissent rien."""
import ast
import re
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
REFAITS = ["src"]
# sans fonction : chemins, constantes ; version.py est réécrit par la publication (publier.yml) et tour/config.py est
# chargé par son chemin dans un test (src/tour/ : branche main seulement)
SANS_FONCTION = {"src/web/chemins.py", "src/version.py", "src/tour/config.py"}
LIGNES_MAX = 30


def fichiers():
    return sorted(f for d in REFAITS for f in (RACINE / d).rglob("*.py") if "__pycache__" not in f.parts)


def nom_du_fichier(definition):
    """Nom de fichier attendu : celui de la fonction, ou celui de la classe en minuscules séparées par « _ »."""
    if isinstance(definition, ast.ClassDef):
        return re.sub(r"(?<!^)(?=[A-Z])", "_", definition.name).lower()
    return definition.name


@pytest.mark.parametrize("f", fichiers(), ids=lambda f: str(f.relative_to(RACINE)))
def test_un_fichier_une_fonction(f):
    arbre = ast.parse(f.read_text(encoding="utf-8"))
    definitions = [n for n in arbre.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
    if f.name in ("__init__.py", "__main__.py") or f.relative_to(RACINE).as_posix() in SANS_FONCTION:
        assert not definitions, f"{f.name} : rien ne se définit ici (seulement constantes, état et ré-exports)"
    else:
        assert len(definitions) == 1, f"{len(definitions)} définitions de haut niveau (une seule attendue)"
        assert nom_du_fichier(definitions[0]) == f.stem, f"{definitions[0].name} est dans {f.stem}.py"


@pytest.mark.parametrize("f", fichiers(), ids=lambda f: str(f.relative_to(RACINE)))
def test_fonctions_courtes_sans_global(f):
    for n in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
        assert not isinstance(n, (ast.Global, ast.Nonlocal)), f"« global » ligne {n.lineno}"
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            debut = min([n.lineno] + [d.lineno for d in n.decorator_list])
            assert n.end_lineno - debut + 1 <= LIGNES_MAX, f"{n.name} : {n.end_lineno - debut + 1} lignes (max {LIGNES_MAX})"


def test_dossiers_refaits_existent():
    assert all((RACINE / d).is_dir() for d in REFAITS)
    assert all((RACINE / f).is_file() for f in SANS_FONCTION if not f.startswith("src/tour/") or (RACINE / "src/tour/__init__.py").is_file())
