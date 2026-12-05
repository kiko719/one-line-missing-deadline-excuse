#!/usr/bin/env python3
"""One-line entry for make.fun bounty
u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.

Prints the single sentence (the entry) to stdout and, when a grader
output directory is available, writes it to answer.txt there. Python
standard library only; deterministic; exits 0.
"""

import os

LINE = "The tests passed, the build was green \u2014 and then the deadline filed a bug report titled 'agent is late.'"


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "answer.txt"), "w",
                  encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
