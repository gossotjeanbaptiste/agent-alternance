import rapport
import routines
from rapport import ia


def lancer(args, lignes=None, type_="moi"):
    """Lance la rédaction en arrière-plan pour la période demandée ; type_ : "moi" ou "ecole". Renvoie (ok, message)."""
    if type_ not in rapport.consignes_ia.TYPES:
        return False, "Type de rapport inconnu."
    import redaction
    if routines.en_cours():
        return False, "Une routine est en cours (elle utilise le modèle) : attends qu'elle se termine."
    if not redaction.VERROU.acquire(blocking=False):
        return False, "Le modèle est déjà en train d'écrire : attends qu'il ait fini."
    try:
        r = rapport.generer(args, lignes)
    except Exception as e:
        redaction.VERROU.release()
        return False, f"Lecture du tableau impossible : {e}"
    ia.ETAT.update(etat="en cours", fichier="", message=f"Le modèle rédige le rapport {rapport.consignes_ia.TYPES[type_]} "
                "(réveil de la tour et chargement compris, compte quelques minutes)…")
    ia.threading.Thread(target=ia._travail, args=(r, type_), daemon=True).start()
    return True, ia.ETAT["message"]
