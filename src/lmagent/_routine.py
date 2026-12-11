import sys
import lmagent


def _routine(nom, fois, essai):
    if fois > 1:  # chaque passage dans un processus neuf (comme un lancement manuel)
        import os, boucle, avancement
        code, sortie, ident = 0, lmagent._fichier_de_sortie(), os.getpid()
        try:
            for i in range(fois):
                print(f"\n===== Passage {i + 1}/{fois} =====\n", flush=True)
                avancement.passage(i + 1, fois)
                # le passage écrit dans le MÊME fichier ouvert que la boucle (sinon chacun écrit à sa propre position
                # et les repères « Passage N » écrasent le début du journal) ; modèle et LM Studio restent ouverts
                # jusqu'au dernier passage (src/boucle/)
                r = lmagent.subprocess.call(lmagent.commande_soi() + ["--routine", nom] + essai, stdout=sortie,
                                       stderr=lmagent.subprocess.STDOUT if sortie else None,
                                       env=boucle.environnement(ident, i + 1, fois))
                code = r or code
                sys.stdout.flush()
                if r == avancement.CODE_MESSAGERIE:   # messagerie hors service : les passages suivants n'y feraient rien
                    break
        finally:
            boucle.nettoyer(ident)
        return code
    if nom == "reponses":   # lettre et réponses manquantes des candidatures La Bonne Alternance
        import reponses_lba
        return reponses_lba.main(essai=bool(essai))
    sys.argv = ["alternance"] + essai
    import alternance
    alternance.main(nom)
    return 0
