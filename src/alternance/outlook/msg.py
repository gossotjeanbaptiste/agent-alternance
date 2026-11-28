class Msg(dict):
    """Mail reçu ; le corps n'est lu dans Outlook que si on en a besoin (c'est ce qui est lent)."""
    def __init__(self, ns, **kw):
        super().__init__(**kw)
        self._ns = ns

    def __missing__(self, k):
        if k != "corps":
            raise KeyError(k)
        try:
            v = (self._ns.GetItemFromID(self["id"]).Body or "")[:4000]
        except Exception:
            v = ""
        self["corps"] = v
        return v
