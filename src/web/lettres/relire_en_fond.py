import threading
import lettres


def relire_en_fond():
    """Relit les lettres dans un fil à part (la page s'affiche tout de suite avec les lettres déjà lues).
    Une seule relecture en arrière-plan à la fois ; une erreur laisse l'ancien cache."""
    if lettres.CACHE.get("en_fond"):
        return
    lettres.CACHE["en_fond"] = True

    def fil():
        try:
            lettres._relire()
        except Exception as e:
            print(f"⚠️ Relecture des lettres de la page À postuler : {e}")
        finally:
            lettres.CACHE["en_fond"] = False
    threading.Thread(target=fil, daemon=True, name="relire-lettres").start()
