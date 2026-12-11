import avancement
import routines


def annoncer_fin():
    """Appelée toutes les quelques secondes par le fil de la file d'attente : à la fin d'une routine (lancée ici ou
    programmée), notification Windows « Routine terminée : … » (réglage interface.notifier_fin_routine).
    La routine vue en cours est gardée dans routines.VUE ; une autre qui démarre aussitôt (file d'attente) compte
    comme la fin de la précédente. Renvoie le texte annoncé, ou None."""
    avant, r = routines.VUE["routine"], routines.resume()
    routines.VUE["routine"] = r if r["en_cours"] else None
    if not avant or (r["en_cours"] and r["lancement"] == avant["lancement"]):
        return None
    nom = avant["nom"] or "routine"
    if r["en_cours"]:       # la suivante de la file a démarré : son code ne dit rien de la précédente
        texte = f"Routine terminée : {nom} (« {r['nom']} » démarre)"
    elif nom.endswith("(programmée)"):
        texte = f"Routine terminée : {nom}"                  # code de sortie inconnu ici
    elif r["annulee"]:
        texte = f"Routine annulée : {nom}"
    elif r["code"] == avancement.CODE_MESSAGERIE:
        texte = f"Routine arrêtée : problème de messagerie détecté ({nom}). Le journal dit quoi faire."
    elif r["code"] not in (None, 0):
        texte = f"Routine terminée avec une erreur : {nom}"
    else:
        texte = f"Routine terminée : {nom}"
    import lettres
    lettres.CACHE["quand"] = 0     # nouveaux brouillons : la page À postuler les relit tout de suite
    if r["notifier"]:
        import icone_tache
        icone_tache.notifier("LMAgent", texte)
    return texte
