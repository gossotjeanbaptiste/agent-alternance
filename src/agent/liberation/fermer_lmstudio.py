import agent
import subprocess


def fermer_lmstudio():
    """Ferme LM Studio là où c'est le script qui l'a ouvert (tour et/ou ce PC)."""
    try:
        import tour
        tour.fermer_lmstudio_si_ouvert(log=agent.say)
    except Exception as e:
        agent.log(f"⚠️ Fermeture de LM Studio sur la tour impossible : {e}")
    if agent.LMSTUDIO_LOCAL_OUVERT_PAR_SCRIPT:
        agent.LMSTUDIO_LOCAL_OUVERT_PAR_SCRIPT = False
        agent._lms("server", "stop", timeout=60)
        subprocess.run(["taskkill", "/IM", "Bionic.exe", "/F"], capture_output=True)
        agent.say("🧹 LM Studio fermé sur ce PC (il avait été ouvert par le script)")
