from rapport import bilan


def tout_le_tableau(lignes):
    """Chiffres de tout le tableau (pas seulement de la période) : suivies, en attente, à postuler, entretiens."""
    return {
        "total": len(lignes),
        "en_attente": sum(1 for l in lignes if l.get("Statut") in bilan.EN_ATTENTE),
        "a_postuler": sum(1 for l in lignes if l.get("Statut") in bilan.PAGE_A_POSTULER),
        "total_entretiens": sum(1 for l in lignes if l.get("Statut") in bilan.ENTRETIENS),
    }
