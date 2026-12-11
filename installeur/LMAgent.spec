# -*- mode: python ; coding: utf-8 -*-
# Compilation de LMAgent.exe (dossier dist/LMAgent/) :
#     python -m PyInstaller installeur/LMAgent.spec --noconfirm
# Le .msi est ensuite fabriqué à partir de ce dossier par WiX (installeur/LMAgent.wxs).
from pathlib import Path

RACINE = Path(SPECPATH).resolve().parent

# modules chargés par le code via sys.path (PyInstaller ne les voit pas tout seul) : tous les fichiers .py des
# racines du code, sous-dossiers compris (installeur/modules_du_code.py, vérifié par tests/test_installeur.py)
import sys
sys.path.insert(0, str(RACINE / "installeur"))
from modules_du_code import modules_du_code  # noqa: E402

MODULES = modules_du_code(RACINE) + [
    # dépendances chargées dynamiquement
    "win32com", "win32com.client", "pythoncom", "pywintypes", "win32timezone",
    # icône de la zone de notification
    "pystray", "pystray._win32", "PIL.Image", "PIL.PngImagePlugin",
]

a = Analysis(
    [str(RACINE / "src" / "__main__.py")],      # python src (lmagent.py, à la racine, ne sert que depuis le code)
    pathex=[str(RACINE / p) for p in ("src/alternance", "src/web", "src")],
    datas=[
        (str(RACINE / "LICENSE.md"), "."),      # licence : remise avec le logiciel (section « Notices »)
        (str(RACINE / "web" / "templates"), "web/templates"),
        (str(RACINE / "web" / "static"), "web/static"),
        (str(RACINE / "web" / "extension"), "web/extension"),      # extension Chrome (formulaire prérempli)
        (str(RACINE / "alternance" / "donnees" / "config_alternance.example.json"), "alternance/donnees"),
        (str(RACINE / "alternance" / "donnees" / "profil.example.md"), "alternance/donnees"),
        (str(RACINE / "alternance" / "donnees" / "interdits.example.md"), "alternance/donnees"),
        (str(RACINE / "alternance" / "donnees" / "suivi_alternance.example.xlsx"), "alternance/donnees"),
        (str(RACINE / "config.example.json"), "."),
    ],
    hiddenimports=MODULES,
    excludes=["tkinter", "pytest", "IPython", "numpy"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name="LMAgent",
    icon=str(RACINE / "web" / "static" / "favicon.ico"),
    console=False,         # pas de fenêtre noire : icône près de l'horloge, sortie dans logs/ (voir src/lmagent/)
    upx=False,
)
coll = COLLECT(exe, a.binaries, a.datas, name="LMAgent", upx=False)
