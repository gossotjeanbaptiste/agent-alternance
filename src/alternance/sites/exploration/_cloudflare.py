def _cloudflare(code):
    k = int(code[:2], 16)
    return "".join(chr(int(code[i:i + 2], 16) ^ k) for i in range(2, len(code), 2))
