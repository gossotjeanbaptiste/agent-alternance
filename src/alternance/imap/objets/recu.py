class Recu(dict):
    """Mail reçu ; le corps n'est téléchargé que si on le demande (comme Msg dans outlook.py)."""
    def __init__(self, mail, **kw):
        super().__init__(**kw)
        self._mail = mail

    def __missing__(self, k):
        if k != "corps":
            raise KeyError(k)
        try:
            v = self._mail.Body[:4000]
        except Exception:
            v = ""
        self["corps"] = v
        return v
