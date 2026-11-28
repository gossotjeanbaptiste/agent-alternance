import formulaire_lba


def _cv_valide(p):
    return p.suffix.lower() in formulaire_lba.FORMATS_CV and p.is_file() and p.stat().st_size <= formulaire_lba.TAILLE_CV_MAX
