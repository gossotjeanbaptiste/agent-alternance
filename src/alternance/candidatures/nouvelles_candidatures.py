import commun
import candidatures


def nouvelles_candidatures(suivi, ol):
    n = candidatures.CFG["mails_par_jour"]
    candidatures.say(f"🔎 Recherche de {n} nouvelles entreprises...")
    commun.etape("Recherche de nouvelles entreprises", "liste perso, alertes LinkedIn, La Bonne Alternance")
    choix = candidatures._choisir(suivi, ol, n)
    if not choix:
        candidatures.say("   Aucune nouvelle entreprise trouvée (remplis la feuille « À contacter » ou ajoute un jeton La Bonne Alternance).")
        return
    for k, o in enumerate(choix, 1):
        commun.etape("Rédaction des candidatures", o["entreprise"], k, len(choix),
                     ligne=f"   ⏳ Rédaction pour {o['entreprise']} ({k}/{len(choix)})…")
        candidatures._ecrire_candidature(suivi, ol, o)
