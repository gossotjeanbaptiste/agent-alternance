import reponses
import postuler


def ecrire_reponses_manquantes(s, a_faire):
    deja = reponses.lire()
    manquent = [r for r in a_faire if not reponses.a_des_reponses(deja.get((s.get(r, "Lien") or "").strip()))]
    print(f"{len(manquent)} entreprise(s) sans réponses au formulaire.")
    for row in manquent:
        print(f"   ✍️ {s.get(row, 'Entreprise')}...")
        try:
            postuler.reponses_de(s, row, deja)
        except Exception as e:
            print(f"   ❌ Impossible ({e})")
    print("✅ Terminé : les réponses sont visibles sur la page « À postuler ».")
