import argparse
import commun
import maj_tableau


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voir", action="store_true", help="affiche l'état sans rien modifier")
    maj_tableau.VOIR = ap.parse_args().voir
    if maj_tableau.VOIR:
        commun.ESSAI = True  # empêche toute sauvegarde

    print(f"📬 Lecture de {maj_tableau.nom_messagerie()} (brouillons et mails envoyés)...")
    s = maj_tableau.Suivi(commun.chemin_tableau())
    ol = maj_tableau.ouvrir()
    messagerie = {"envois": ol.envois(120), "brouillons": ol.destinataires_brouillons(),
                  "programmes": ol.programmes()}  # programmes : envois planifiés par toi, en attente de leur heure
    stats = {"auto": 0, "réponses": 0, "attente": 0, "passées": 0}
    for row in list(s.rows()):
        if maj_tableau._traiter_ligne(s, row, messagerie, stats) and not maj_tableau.VOIR:
            s.save()  # sauvegarde après chaque réponse : rien n'est perdu si tu quittes en cours

    for n in sorted(maj_tableau.A_SUPPRIMER, reverse=True):
        s.ws.delete_rows(n)
    s.save()
    print(f"\n📊 {stats['auto']} mise(s) à jour automatique(s), {stats['réponses']} réponse(s) enregistrée(s), "
          f"{stats['attente']} brouillon(s) toujours en attente dans {maj_tableau.nom_messagerie()}, {stats['passées']} passée(s).")
    if maj_tableau.VOIR:
        print("   (mode --voir : rien n'a été modifié)")
