import re


def _a_un_formulaire(html):
    """Formulaire de contact : un <form> avec un champ de message, ou une extension de formulaires connue."""
    for f in re.findall(r"<form[\s\S]*?</form>", html, flags=re.I):
        if re.search(r"<textarea", f, re.I) and not re.search(r'type=["\']?search|role=["\']?search', f, re.I):
            return True
    return bool(re.search(r"wpcf7|wpforms|gform_wrapper|hbspt\.forms|formidable|ninja-forms|elementor-form"
                          r"|typeform\.com|jotform", html, re.I))
