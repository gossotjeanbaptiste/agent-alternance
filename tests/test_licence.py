"""Licence PolyForm Noncommercial 1.0.0 : texte officiel, ligne « Required Notice », remise avec l'installeur."""
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]


def test_licence_complete():
    t = (RACINE / "LICENSE.md").read_text(encoding="utf-8")
    assert t.startswith("# PolyForm Noncommercial License 1.0.0")
    assert "## Noncommercial Purposes" in t and "## Definitions" in t
    notices = [l for l in t.splitlines() if l.startswith("Required Notice:")]
    assert any("Copyright" in l and "Jean-Baptiste GOSSOT" in l and "Ethan WISS" in l for l in notices)


def test_licence_dans_l_installeur():
    assert '(str(RACINE / "LICENSE.md"), ".")' in (RACINE / "installeur" / "LMAgent.spec").read_text(encoding="utf-8")
