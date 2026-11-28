import commun
import reponses
import time
import reponses_lba


def main(essai=False):
    import agent
    import postuler
    commun.ESSAI = essai
    agent.log("===== ROUTINE RÉPONSES LA BONNE ALTERNANCE =====")
    t0 = time.time()
    s = reponses_lba.Suivi(commun.chemin_tableau())
    lignes = [r for r in s.rows() if s.get(r, "Statut") == reponses_lba.LBA and (s.get(r, "Lien") or "").strip()]
    reponses_lba.say(f"🎓 {len(lignes)} candidature(s) à postuler sur La Bonne Alternance")
    lettres = postuler.lettres_des_brouillons()
    deja = reponses.lire()
    a_faire = []
    for r in lignes:
        lien = (s.get(r, "Lien") or "").strip()
        manque = reponses.manque(reponses_lba.LBA, lien, bool(lettres.get(lien)), deja)
        if manque:
            a_faire.append((r, manque))
    if not a_faire:
        reponses_lba.say("✅ Rien à écrire : toutes ont déjà leur lettre et leurs réponses.")
        return 0
    reponses_lba.say(f"✍️ {len(a_faire)} à compléter{' (essai : rien ne sera enregistré)' if essai else ''}")
    faites, erreurs = reponses_lba._ecrire_tout(s, a_faire, deja)
    minutes = round((time.time() - t0) / 60)
    reponses_lba.say(f"✅ Routine « réponses » terminée en {minutes} min : {faites} candidature(s) complétée(s)"
        + (f", {erreurs} en échec" if erreurs else "") + ". Tout est sur la page « À postuler ».")
    return 1 if erreurs and not faites else 0
