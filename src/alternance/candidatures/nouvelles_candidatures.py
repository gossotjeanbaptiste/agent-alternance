import commun
import candidatures


def nouvelles_candidatures(suivi, ol):
    n = candidatures.CFG["mails_par_jour"]
    candidatures.say(f"🔎 Recherche de {n} nouvelles entreprises...")
    commun.etape("Recherche de nouvelles entreprises", "liste perso, alertes LinkedIn, La Bonne Alternance, annuaire")
    choix = candidatures._choisir(suivi, ol, n)
    if not choix:
        candidatures.say("   Aucune nouvelle entreprise trouvée : toutes celles des sources sont déjà dans le tableau ou écartées "
                         "(remplis la feuille « À contacter », ou élargis la distance et les activités dans les Paramètres).")
        return
    for k, o in enumerate(choix, 1):
        commun.etape("Rédaction des candidatures", o["entreprise"], k, len(choix),
                     ligne=f"   ⏳ Rédaction pour {o['entreprise']} ({k}/{len(choix)})…")
        candidatures._ecrire_candidature(suivi, ol, o)
