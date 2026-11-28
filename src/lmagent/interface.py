def interface():
    import mise_a_jour
    if mise_a_jour.au_demarrage():   # version installée : nouvelle version -> installation puis redémarrage
        return 0
    import app
    import icone_tache
    import routines
    # fermeture pour une mise à jour : la tour n'est pas mise en veille (LMAgent se relance tout de suite)
    mise_a_jour.surveiller(routines.en_cours, fermer=lambda: icone_tache.quitter(par_l_utilisateur=False))
    mise_a_jour.annoncer()           # nouvelle version annoncée dans les pages (installer / télécharger)
    app.lancer_interface()
    return 0
