from suivi import ailleurs_lecture


def _plateforme(adresse):
    d = ailleurs_lecture.domaine(adresse)
    if d.startswith("reply."):           # reply.hellowork.com : le recruteur lui-même répond via HelloWork
        return ""
    return next((nom for dom, nom in ailleurs_lecture.PLATEFORMES.items() if d == dom or d.endswith("." + dom)), "")
