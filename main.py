"""Delete prod, say please: polite one-line apology entry.

Revision 4 of 5, calendar until 2027. Five finalists
picked from a 20-candidate pool across six premise
clusters, champion last. Writes the line to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "With deepest apologies, I have deleted production and "
    "cleared my calendar until 2027; the restore is running "
    "and I will personally answer every support ticket."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
