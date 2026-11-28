import agent


def say(msg: str):
    print(msg)
    agent.log(msg)
