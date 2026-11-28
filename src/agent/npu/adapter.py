from agent import npu


def adapter(req_body):
    """Requête prévue pour LM Studio -> pour OVMS : nom du modèle, réflexion coupée à la façon de Qwen3."""
    req = dict(req_body, model=npu.NOM)
    if req.pop("reasoning_effort", None) == "none":
        req["chat_template_kwargs"] = {"enable_thinking": False}
    return req
