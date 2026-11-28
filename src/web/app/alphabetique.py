def alphabetique(liste):
    """Tri alphabétique à la française : sans tenir compte des accents ni des majuscules (« À postuler » avec les A)."""
    import unicodedata

    def cle(t):
        return "".join(c for c in unicodedata.normalize("NFD", str(t)) if unicodedata.category(c) != "Mn").casefold()
    return sorted(liste, key=cle)
