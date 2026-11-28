def libelle_semaine(jour):
    """Semaine ISO du jour : (« Semaine 47 », « 2026 »). L'année est celle de la semaine ISO : le 01/01/2027 est
    dans la semaine 53 de 2026."""
    annee, semaine, _ = jour.isocalendar()
    return f"Semaine {semaine}", str(annee)
