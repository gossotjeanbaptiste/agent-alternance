from pathlib import Path


def cv_pour_le_navigateur(cv):
    """{"nom", "type", "contenu" (base64)} : le CV tel que remplir.js le joint au formulaire (None sans CV)."""
    import base64
    if not cv:
        return None
    p = Path(cv)
    typ = {".pdf": "application/pdf", ".doc": "application/msword",
           ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document"}.get(p.suffix.lower(), "")
    return {"nom": p.name, "type": typ, "contenu": base64.b64encode(p.read_bytes()).decode()}
