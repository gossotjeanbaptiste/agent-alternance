import sys


def script(module, args, options):
    sys.argv = [module] + [a for a in args if a in options]
    m = __import__(module)
    m.main()
    return 0
