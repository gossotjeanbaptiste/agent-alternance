def _derniere_reponse(m, lu):
    quoi = lu.resume or f"accusé de réception ({lu.plateforme})"
    return f"{m['date']:%Y-%m-%d %H:%M} [{lu.type}] {quoi}"
