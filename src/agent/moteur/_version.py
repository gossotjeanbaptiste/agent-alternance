import re


def _version(nom):
    """'llama.cpp-...@2.72.0' -> (2, 72, 0)"""
    v = nom.split("@")[-1] if "@" in nom else "0"
    return tuple(int(x) for x in re.findall(r"\d+", v)[:3])
