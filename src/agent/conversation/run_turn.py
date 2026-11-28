import agent
from agent import conversation


def run_turn(messages):
    for _ in range(agent.CONFIG["etapes_max"]):
        msg = conversation.chat(messages)
        thinking = msg.get("reasoning_content") or msg.get("reasoning")
        if thinking and agent.CONFIG["afficher_reflexion"]:
            print(f"\033[90m💭 {thinking.strip()}\033[0m")

        entry = {"role": "assistant", "content": msg.get("content") or ""}
        if msg.get("tool_calls"):
            entry["tool_calls"] = msg["tool_calls"]
        messages.append(entry)
        if not msg.get("tool_calls"):
            return msg.get("content") or ""

        for call in msg["tool_calls"]:
            result = conversation._executer(call)
            agent.log(f"   -> {result[:300]}")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
    return "(limite d'étapes atteinte)"
