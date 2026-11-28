import sys


def agent(args):
    i = args.index("--agent")
    sys.argv = ["agent"] + args[i + 1:]
    import agent as module_agent
    module_agent.main()
    return 0
