import emplacements
import commun


def enregistrer_profil(texte):
    """Écrit profil.md (relu au lancement de chaque routine). Renvoie (ok, message)."""
    texte = str(texte or "").replace("\r\n", "\n").strip()
    if len(texte) < 50:
        return False, "Profil trop court : c'est ce qui guide l'écriture des mails."
    emplacements.ecrire_d_un_coup(commun.donnees.chemin("profil.md"), texte[:50000] + "\n")
    return True, "Profil enregistré (pris en compte à la prochaine routine)."
