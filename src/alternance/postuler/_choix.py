import postuler


def _choix(texte, rep):
    """Touches de l'assistant : voir, recopier la lettre, copier une réponse… Renvoie le choix final
    ("o" envoyé, "p" passer, "a" abandonner, "q" quitter, "" passer)."""
    while True:
        r = input("   [o] envoyé  [p] passer  [a] abandonner  [v] voir tout  "
                  "[c] recopier la lettre  [1-3] copier une réponse  [q] quitter > ").strip().lower()
        if r == "v":
            print("\n" + texte + "\n")
            for t, x in rep:
                print(f"── {t}\n{x}\n")
        elif r == "c":
            postuler.copier(texte)
            print("   📋 Lettre recopiée.")
        elif r.isdigit() and 1 <= int(r) <= len(rep):
            postuler.copier(rep[int(r) - 1][1])
            print(f"   📋 Réponse copiée : {rep[int(r) - 1][0]}")
        elif r in ("o", "p", "a", "q", ""):
            return r
