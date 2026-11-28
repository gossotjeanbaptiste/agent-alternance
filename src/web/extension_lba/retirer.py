import extension_lba


def retirer(jeton, origine):
    """Données du jeton (retirées : un seul usage), seulement pour l'extension LMAgent ; sinon None."""
    if origine != extension_lba.ORIGINE:
        return None
    with extension_lba.VERROU:
        extension_lba._purger(extension_lba.time.time())
        trouve = extension_lba.EN_ATTENTE.pop(jeton, None)
    return trouve[1] if trouve else None
