import re
from suivi import lecture


def transfert_rate(m):
    """Vrai pour un avis de non-remise dû au transfert automatique raté du destinataire (voir TRANSFERT_RATE)."""
    avis = "REPORT" in m["classe"].upper() or re.search(lecture.NON_REMIS, m["sujet"], re.I)
    return bool(avis and re.search(lecture.TRANSFERT_RATE, m["corps"] or "", re.I))
