import re


def _cuda(nom):
    """Version CUDA dans le nom du moteur : cuda13 -> 13, cuda12 -> 12, cuda -> 11 (ancien)."""
    m = re.search(r"nvidia-cuda(\d*)", nom)
    return int(m.group(1)[:2]) if m and m.group(1) else (11 if m else 0)
