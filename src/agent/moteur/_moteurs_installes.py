import agent
import re


def _moteurs_installes():
    """Moteurs llama.cpp installés -> {nom@version: sélectionné?}"""
    res = {}
    for ligne in agent._lms("runtime", "ls").stdout.splitlines():
        m = re.match(r"\s*(llama\.cpp-\S+@\S+)", ligne)
        if m:
            res[m.group(1)] = "✓" in ligne
    return res
