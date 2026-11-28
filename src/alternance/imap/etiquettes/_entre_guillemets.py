def _entre_guillemets(texte):
    return '"' + texte.replace("\\", "\\\\").replace('"', '\\"') + '"'
