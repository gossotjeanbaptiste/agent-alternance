import json
import re
from agent import npu_installation


def regler_graphe():
    """Graphe du modèle réglé pour le NPU : appareil, tailles fixes, cache de compilation (démarrages suivants
    en quelques secondes) et cache du début des consignes (le profil, commun à toutes les lettres)."""
    g = npu_installation.dossier_modele() / "graph.pbtxt"
    texte = g.read_text(encoding="utf-8-sig")
    texte = re.sub(r'\n\s*device: "[A-Z]+",', "", texte)
    texte = re.sub(r"\n\s*plugin_config: '[^']*',", "", texte)
    conf = {"MAX_PROMPT_LEN": npu_installation.CONSIGNE_MAX, "MIN_RESPONSE_LEN": npu_installation.REPONSE_MIN,
            "CACHE_DIR": (npu_installation.dossier() / "cache").as_posix(),
            "DEVICE_PROPERTIES": {"NPU": {"NPUW_LLM_ENABLE_PREFIX_CACHING": True}}}
    ajout = f'\n            device: "NPU",\n            plugin_config: \'{json.dumps(conf)}\','
    texte, n = re.subn(r"(max_num_seqs:\s*\d+,)", lambda m: m.group(1) + ajout, texte, count=1)
    if not n:
        raise RuntimeError("graphe du modèle inattendu (max_num_seqs absent)")
    g.write_text(texte, encoding="utf-8")
