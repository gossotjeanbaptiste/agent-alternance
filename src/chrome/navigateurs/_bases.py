import os


def _bases():
    return [b for b in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)"),
                        os.environ.get("LOCALAPPDATA")) if b]
