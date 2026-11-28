import pays


def indices_etrangers(texte):
    return [p for motif, p in pays.ETRANGER if motif.search(texte)]
