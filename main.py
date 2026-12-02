"""The funniest thing your fridge would say.

Reads fridge.txt and prints the line. Run it with:

    python3 main.py
"""

import os
import sys


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "fridge.txt")
    line_no = 1
    args = list(argv)
    if "--line" in args:
        i = args.index("--line")
        if i + 1 < len(args):
            try:
                line_no = int(args[i + 1])
            except ValueError:
                pass
        args = args[:i] + args[i + 2:]
    if args:
        path = args[0] if os.path.isabs(args[0]) else os.path.join(here, args[0])
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    if not lines:
        print("The fridge is empty. So is my patience.")
        return 0
    if line_no < 1 or line_no > len(lines):
        print("No such line. The fridge only says so much.")
        return 1
    print(lines[line_no - 1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
