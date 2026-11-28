import agent
from agent import npu_installation


def modele():
    return agent.CONFIG.get("modele_npu") or npu_installation.MODELE_NPU
