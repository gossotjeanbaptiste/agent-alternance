"""Outils PowerShell et web, liste des outils donnée au modèle, consigne système."""
from agent.fichiers import create_folder  # noqa: F401  (lu par les fonctions du paquet)
from agent.fichiers import delete_file  # noqa: F401  (lu par les fonctions du paquet)
from agent.fichiers import disk_space  # noqa: F401  (lu par les fonctions du paquet)
from agent.fichiers import list_dir  # noqa: F401  (lu par les fonctions du paquet)
from agent.fichiers import move_file  # noqa: F401  (lu par les fonctions du paquet)
from agent.fichiers import read_file  # noqa: F401  (lu par les fonctions du paquet)
from agent.fichiers import write_file  # noqa: F401  (lu par les fonctions du paquet)


S = {"type": "string"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.outils.nom
from .run_powershell import run_powershell  # noqa: E402,F401
from .fetch_url import fetch_url  # noqa: E402,F401
from .system_prompt import system_prompt  # noqa: E402,F401

TOOLS = {
    "list_dir": (list_dir, "Liste un dossier avec taille et date de modification de chaque élément.",
                 {"path": {**S, "description": "Relatif au workspace, ou absolu dans un dossier autorisé"}}, []),
    "read_file": (read_file, "Lit un fichier texte.", {"path": S}, ["path"]),
    "write_file": (write_file, "Crée ou remplace un fichier texte (l'ancienne version va à la corbeille).",
                   {"path": S, "content": S}, ["path", "content"]),
    "move_file": (move_file, "Déplace ou renomme un fichier/dossier. Si la destination est un dossier existant, le fichier va dedans.",
                  {"source": S, "destination": S}, ["source", "destination"]),
    "create_folder": (create_folder, "Crée un dossier.", {"path": S}, ["path"]),
    "delete_file": (delete_file, "Met un fichier/dossier à la corbeille (récupérable).", {"path": S}, ["path"]),
    "disk_space": (disk_space, "Espace disque libre sur chaque lecteur.", {}, []),
    "run_powershell": (run_powershell, "Exécute une commande PowerShell (souvent interdit en mode automatique).",
                       {"command": S}, ["command"]),
    "fetch_url": (fetch_url, "Télécharge une page web et renvoie son texte.", {"url": S}, ["url"]),
}
TOOL_SCHEMAS = [
    {"type": "function", "function": {
        "name": n, "description": d,
        "parameters": {"type": "object", "properties": p, "required": r}}}
    for n, (_, d, p, r) in TOOLS.items()
]
