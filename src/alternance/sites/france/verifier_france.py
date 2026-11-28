import reglages


def verifier_france():
    return bool(reglages.valeur("sites.verifier_france"))
