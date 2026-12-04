"""Entry for make.fun bounty u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.

Writes one original one-sentence excuse for arriving late to a meeting
to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = "Sorry I'm late \u2014 the elevator tried to unionize and held me hostage between floors until I agreed to negotiate its demands."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
