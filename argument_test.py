import argparse

parser = argparse.ArgumentParser()

parser.add_argument("command", choices=["scan","history","report"])
parser.add_argument("target",nargs="?", default=".")

args = parser.parse_args()


print(args.command)
print(args.target)