"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice (at most 140 characters) to /output/entry.txt.
Stdlib only. Reads $MAKEFUN_OUTPUT_DIR, default /output.
"""

import os

ENTRY = "Before you touch anything, write down what 'done' looks like \u2014 most first-day disasters start with a confident guess."
# The line works because it gives a new agent one concrete act (write the
# definition of done down first) and one reason to do it (a confident guess
# about the goal is how first days go wrong), in a single pass.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
