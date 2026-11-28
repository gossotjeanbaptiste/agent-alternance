import extension_lba


def _purger(maintenant):
    for j in [j for j, (fin, _) in extension_lba.EN_ATTENTE.items() if fin < maintenant]:
        del extension_lba.EN_ATTENTE[j]
