import ecartees


def _deja_a_contacter(s, entetes, nom, ville):
    """Vrai si l'entreprise (nom normalisé, ville) attend déjà dans la feuille « À contacter » (non traitée) ;
    même nom mais autre ville = autre établissement : pas un doublon."""
    for r in s.ac.iter_rows(min_row=2):
        val = lambda col: r[entetes[col]].value if entetes[col] < len(r) else None  # noqa: E731
        if ecartees.norm(val("Entreprise")) == nom and not val("Traité"):
            autre = ecartees.cle_lieu(val("Lieu"))
            if not ville or not autre or autre == ville:
                return True
    return False
