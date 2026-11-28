import tour


def _fermer_lmstudio():
    tour.LMSTUDIO_OUVERT_PAR_SCRIPT = True
    tour.fermer_lmstudio_si_ouvert()
