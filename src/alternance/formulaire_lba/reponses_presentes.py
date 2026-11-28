def reponses_presentes(reponses):
    return any(str(t or "").strip() for cle, t in (reponses or {}).items() if cle != "lettre")
