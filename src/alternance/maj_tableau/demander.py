import maj_tableau


def demander(question, choix):
    """choix : {"1": "libellé", ...}. Renvoie la clé choisie, ou "" pour passer."""
    if maj_tableau.VOIR:
        return ""
    print(f"\n   {question}")
    print("     0. Rien fait pour l'instant (la ligne reste telle quelle)")
    for k, v in choix.items():
        print(f"     {k}. {v}")
    while True:
        r = input("   Ton choix (0 ou Entrée = rien fait) > ").strip().lower()
        if r in ("", "0"):
            return ""
        if r in choix:
            return r
        print("   Réponse non reconnue.")
