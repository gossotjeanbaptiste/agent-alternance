def _ouvrir_dans_chrome(lien, donnees, port, extension, site=False):
    """Chrome : l'extension LMAgent dans le Chrome habituel, ou une fenêtre Chrome à part pilotée par LMAgent.
    Renvoie (ok, message)."""
    if extension:
        import extension_lba
        extension_lba.ouvrir_dans_chrome(lien, extension_lba.deposer(donnees), port)
        return True, (f"{'Page' if site else 'Fiche'} ouverte dans ton Chrome : l'extension LMAgent remplit le formulaire "
                      "(rien ne se remplit ? installe ou recharge l'extension, voir l'aide en haut de la page"
                      + ("; ou clique son icône sur la page" if site else "") + "). Relis puis "
                      "envoie toi-même, et enfin « ✅ Envoyée » ici")
    import formulaire_lba_chrome
    return formulaire_lba_chrome.ouvrir_et_remplir(lien, donnees, site=site)
