import subprocess
from agent import npu_installation


def installer_modele(log):
    """Modèle téléchargé par OVMS lui-même (Hugging Face), graphe préparé pour le NPU."""
    log(f"   Téléchargement du modèle {npu_installation.modele()} pour le NPU (~5 Go)...")
    r = subprocess.run([str(npu_installation.exe()), "--pull", "--source_model", npu_installation.modele(), "--model_repository_path",
                        str(npu_installation.dossier() / "modeles"), "--target_device", "NPU", "--task", "text_generation",
                        "--tool_parser", "hermes3", "--reasoning_parser", "qwen3"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=7200)
    if r.returncode or not (npu_installation.dossier_modele() / "graph.pbtxt").exists():
        raise RuntimeError(f"téléchargement du modèle impossible : {(r.stderr or r.stdout).strip()[-300:]}")
    npu_installation.regler_graphe()
