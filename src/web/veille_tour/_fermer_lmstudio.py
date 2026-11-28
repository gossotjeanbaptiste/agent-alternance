def _fermer_lmstudio(tour, journal):
    """LM Studio fermé sur la tour avant sa mise en veille (modèle déchargé, carte graphique libérée)."""
    if not tour.lmstudio_ouvert_tour():
        return
    journal("🧹 Fermeture de LM Studio sur la tour...")
    lms = str(tour.T.get("lms_tour") or "lms").replace("'", "''")
    tour.ps_distant(f"& '{lms}' server stop | Out-Null; Start-Sleep 2; "
                    "Stop-Process -Name Bionic -ErrorAction SilentlyContinue", timeout=60)
    journal("   ✅ LM Studio fermé sur la tour")
