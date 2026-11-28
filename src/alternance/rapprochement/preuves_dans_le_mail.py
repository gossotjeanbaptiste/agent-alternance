import re
import rapprochement


def preuves_dans_le_mail(corps, entreprise, adresse="", lieu="", telephone="", site=""):
    """Preuves, dans le texte du mail (signature surtout), qu'il vient bien de cette entreprise :
    son domaine (adresses — plusieurs possibles, « a@x.fr; b@y.fr » — ou site), son numéro de téléphone, ou son nom accompagné de son code postal / sa ville.
    Renvoie la liste des preuves trouvées (vide si aucune)."""
    from tableau import cle_lieu
    texte = rapprochement._sans_accents(corps)
    preuves = []
    domaines = {d for d in [rapprochement.domaine(a) for a in rapprochement.adresses(adresse)] + [rapprochement._domaine_du_site(site)]
                if d and d not in rapprochement.DOMAINES_PERSO}
    for d in sorted(domaines):
        # www.forgeval-dev.fr ou contact@forgeval-dev.fr oui ; notre-forgeval-dev.fr.example non
        if re.search(rf"(?<![a-z0-9-]){re.escape(d)}(?!\.?[a-z0-9-])", texte):
            preuves.append(f"domaine {d}")
    chiffres = re.sub(r"\D", "", str(telephone or ""))
    if len(chiffres) >= 9:
        for numero in re.findall(r"(?:\+|00)?\d[\d .()-]{7,}\d", texte):
            n = re.sub(r"\D", "", numero)
            if len(n) >= 9 and n[-9:] == chiffres[-9:]:
                preuves.append(f"téléphone {telephone}")
                break
    nom = re.sub(r"[^a-z0-9]", "", rapprochement._sans_accents(entreprise))
    if len(nom) >= 5 and nom in re.sub(r"[^a-z0-9]", "", texte):
        cp = re.search(r"\b\d{5}\b", str(lieu or ""))
        ville = cle_lieu(lieu)
        if cp and re.search(rf"\b{cp.group(0)}\b", texte):
            preuves.append(f"nom et code postal {cp.group(0)}")
        elif len(ville) >= 4 and ville in re.sub(r"[^a-z]", "", texte):
            preuves.append("nom et ville")
    return preuves
