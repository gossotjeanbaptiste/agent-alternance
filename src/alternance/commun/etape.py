def etape(texte, detail="", k=None, n=None, ligne=None):
    """Étape en cours, affichée en direct par la page Routines (src/avancement/). ligne : texte écrit aussi dans
    le journal de la routine (affiché seulement, pas noté dans le journal du jour : le Rapport ne le compte pas)."""
    if ligne:
        print(ligne, flush=True)
    try:
        import avancement
        avancement.etape(texte, detail, k, n)
    except Exception:
        pass
