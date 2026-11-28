from tour import diagnostic


def lire_diagnostic(sortie):
    """Phrase de diagnostic d'après la sortie de diagnostic_lmstudio (testable sans la tour)."""
    if sortie is None:
        return "la tour ne répond plus en SSH (éteinte ou en veille ?)."
    v = dict(l.split("=", 1) for l in sortie.splitlines() if "=" in l)
    if not v.get("SESSION", "").strip():
        return ("aucune session Windows n'est ouverte sur la tour : ouvre ta session (elle peut rester verrouillée), "
                "puis réessaie.")
    if v.get("APPLI", "").strip() == "False":       # lms est là, mais plus l'appli (mise à jour interrompue)
        attente = v.get("EN_ATTENTE", "").strip()
        return ("l'appli LM Studio n'est plus installée sur la tour (mise à jour interrompue ?) : "
                + (f"lance l'installeur resté sur la tour ({attente}), puis réessaie." if attente
                   else "réinstalle LM Studio sur la tour, puis réessaie."))
    if v.get("LMS", "").strip() == "False":
        return (f"lms.exe introuvable sur la tour ({diagnostic.T['lms_tour']}) : corrige « Chemin de lms.exe sur la tour » "
                "dans Paramètres → Tour.")
    if v.get("BIONIC", "").strip() == "True":
        return (f"LM Studio est ouvert mais son serveur ne répond pas sur le port {diagnostic.T['port_serveur']} : "
                "démarre le serveur dans LM Studio (onglet Developer) ou vérifie le port dans Paramètres → Tour.")
    code = v.get("TACHE", "").strip()
    if code and code not in ("0", "267009"):        # 267009 = la tâche tourne encore
        return (f"la tâche qui lance LM Studio a échoué (code {code}) : ouvre LM Studio une fois à la main sur la "
                "tour (une fenêtre de mise à jour ou de connexion le bloque peut-être).")
    return ("LM Studio ne s'est pas lancé : ouvre-le une fois à la main sur la tour (une fenêtre de mise à jour ou "
            "de première ouverture le bloque peut-être), puis réessaie.")
