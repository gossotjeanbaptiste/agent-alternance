import webbrowser
import postuler


def _proposer(s, row, numero, lettres, sig, deja):
    """Une candidature : lettre (écrite par le modèle si besoin) copiée, page ouverte, réponses prêtes, puis le choix.
    Renvoie le choix, ou None si la lettre n'a pas pu être écrite (on passe)."""
    ent, lien = s.get(row, "Entreprise"), (s.get(row, "Lien") or "").strip()
    print(f"\n━━ {numero} · {ent} — {s.get(row, 'Poste') or ''} ({s.get(row, 'Lieu') or ''})")
    lettre = lettres.get(lien)
    if not lettre:
        print("   (pas de brouillon pour cette entreprise : le modèle écrit la lettre...)")
        try:
            lettre = postuler.ecrire_lettre(s, row)
        except Exception as e:
            print(f"   ❌ Impossible d'écrire la lettre ({e}) : on passe.")
            return None
    texte = lettre + ("\n\n" + sig if sig else "")
    postuler.copier(texte)
    if lien.startswith("http"):
        webbrowser.open(lien)
        print("   🌐 Page ouverte dans ton navigateur.")
    else:
        print("   ⚠️ Pas de lien dans le tableau pour cette entreprise.")
    print("   📋 Lettre copiée : colle-la dans le champ message (Ctrl+V).")
    return postuler._choix(texte, postuler._reponses_pretes(s, row, deja))
