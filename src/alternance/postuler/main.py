import commun
import reponses
import sys
import postuler


# --- Programme -------------------------------------------------------------------------
def main():
    s = postuler.Suivi(commun.chemin_tableau())
    a_faire = [r for r in s.rows() if (s.get(r, "Statut") or "") in postuler.A_POSTULER]
    if not a_faire:
        print("Aucune candidature « À postuler » dans le tableau. 👍")
        return
    if "--reponses" in sys.argv:
        postuler.ecrire_reponses_manquantes(s, [r for r in a_faire if postuler.questions(s, r)])
        return
    deja = reponses.lire()
    sig, lettres = postuler._preparer(len(a_faire))
    faites = 0
    for i, row in enumerate(a_faire, 1):
        r = postuler._proposer(s, row, f"{i}/{len(a_faire)}", lettres, sig, deja)
        if r is None:
            continue
        if r == "q":
            break
        faites += postuler._noter_choix(s, row, r)
        s.save()  # enregistré après chaque entreprise
    print(f"\n✅ {faites} candidature(s) envoyée(s) cette fois-ci. "
          "S'il reste d'anciens brouillons « [À postuler…] » pour elles, tu peux les supprimer.")
