def analyser_nvidia_smi(sortie):
    """« 5120, 8188, 87 » -> {"libre_mo": 3068, "total_mo": 8188, "utilisation": 87}"""
    try:
        utilise, total, charge = [int(float(x)) for x in sortie.strip().splitlines()[0].split(",")[:3]]
        return {"libre_mo": total - utilise, "total_mo": total, "utilisation": charge}
    except Exception:
        return None
