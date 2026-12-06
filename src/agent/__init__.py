"""
Agent IA local — LM Studio + Qwen3.5 9B
Aucune dépendance externe (bibliothèque standard Python uniquement).

Modes :
    python src --agent                          -> chat interactif (demande avant chaque action)
    python src --agent --tache trier            -> exécute taches/trier.txt sans intervention
    python src --agent --task "consigne"        -> exécute une consigne sans intervention

Réglages : config.json   |   Journal : logs/   |   Fichiers "supprimés" : corbeille/

Ce paquet tient la configuration et l'état partagé (serveur choisi, modèles à décharger…). Ses modules lisent
cet état et s'appellent entre eux par `agent.X` : une valeur ou une fonction se remplace (tests) à un seul endroit.
    fichiers/        outils de fichiers proposés au modèle (limités aux dossiers autorisés)
    outils/          PowerShell, page web, liste des outils et consigne système
    lmstudio/        appels de base à LM Studio (API REST, lms.exe)
    moteur/          choix du moteur LM Studio (CUDA, Vulkan, processeur)
    materiel/        carte graphique dédiée ou intégrée, NPU Intel
    local/           ce PC, dans l'ordre : carte dédiée, NPU, carte du processeur, processeur
    npu/             le modèle sur le NPU (OpenVINO Model Server) ; npu_installation/ : téléchargements
    serveur/         choix du serveur (tour puis ce PC), chargement du modèle, requêtes
    liberation/      à la fin : modèle déchargé, LM Studio refermé, tour rendormie
    conversation/    chat interactif, tâches automatiques, ligne de commande
"""
import atexit
import json
import os
from pathlib import Path

import emplacements  # où vivent config, journaux… : dossier du projet ou %APPDATA%\LMAgent

WORKSPACE = emplacements.dossier("workspace")
CORBEILLE = emplacements.dossier("corbeille")
LOGS = emplacements.dossier("logs")
TACHES = emplacements.dossier("taches")
for d in (WORKSPACE, CORBEILLE, LOGS, TACHES):
    d.mkdir(parents=True, exist_ok=True)

CONFIG = {
    "modele": "qwen/qwen3.5-9b",
    "contexte": 16384,
    "dossiers_autorises": [],
    "powershell_en_auto": False,
    "etapes_max": 20,
    "afficher_reflexion": False,
}
if emplacements.config_agent().exists():
    CONFIG.update(json.loads(emplacements.config_agent().read_text(encoding="utf-8")))


from .utiliser_tour import utiliser_tour  # noqa: E402,F401
from .modele_actif import modele_actif  # noqa: E402,F401


LMS = Path(os.path.expanduser(CONFIG.get("lms_local") or "~/.lmstudio/bin/lms.exe"))
ALLOWED = [WORKSPACE] + [Path(os.path.expanduser(p)).resolve() for p in CONFIG["dossiers_autorises"]]
AUTO = False          # passe à True en mode --task / --tache
BASE_URL = None       # choisi par ensure_server()
SERVEUR = "?"         # nom du PC qui fait tourner le modèle (pour le journal)
MODELE_SERVEUR = None  # clé « modele » du serveur choisi (ex. Qwen sur ce PC, Gemma sur la tour) ; None = réglage « modele »
MOTEUR = "lmstudio"   # « openvino » quand le modèle tourne sur le NPU de ce PC (requêtes adaptées)
ECARTES = []          # serveurs qui ont lâché en cours de route : pas réessayés
A_DECHARGER = []      # modèles chargés par le script, déchargés à la fin pour libérer la VRAM
TOUR_REVEILLEE = False  # True si c'est le script qui a sorti la tour de veille -> on la rendort à la fin
LMSTUDIO_LOCAL_OUVERT_PAR_SCRIPT = False  # True si LM Studio était fermé sur ce PC -> on le referme à la fin


# --- Journal -----------------------------------------------------------------
from .log import log  # noqa: E402,F401
from .say import say  # noqa: E402,F401


# --- Les parties de l'agent (importées après l'état, qu'elles lisent par agent.X) ----------------
from .fichiers import (_confirm, _safe_path, _to_trash, create_folder, delete_file, disk_space,  # noqa: E402
                       list_dir, move_file, read_file, write_file)
from .outils import TOOL_SCHEMAS, TOOLS, fetch_url, run_powershell, system_prompt  # noqa: E402
from .lmstudio import _api, _lms, _lmstudio_local_ouvert, _reachable  # noqa: E402
from .moteur import _cuda, _moteurs_installes, _version, cartes_graphiques, choisir_moteur, type_gpu  # noqa: E402
from .materiel import carte_dediee, carte_integree, est_dediee, est_integree, npu_intel  # noqa: E402
from . import npu, npu_installation  # noqa: E402
from .local import demarrer as demarrer_local, niveaux as niveaux_locaux  # noqa: E402
from .serveur import _charger_distant, _lmstudio_demarre, a_decharger_local, ensure_server, post_chat  # noqa: E402
from .liberation import (_garder_pour_le_passage_suivant, _reprendre_boucle, fermer_lmstudio,  # noqa: E402
                         liberer_modele, remettre_tour_en_veille)
from .conversation import chat, main, run_auto, run_chat, run_turn  # noqa: E402

atexit.register(lambda: liberer_modele())   # en passant par le paquet : la version en place à la fin
