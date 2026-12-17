"""Delete prod, say please: polite one-line apology entry.

Revision 3 of 5, forgive the inconvenience. Five finalists
picked from a 20-candidate pool across six premise
clusters, champion last. Writes the line to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "Please forgive the inconvenience: the production "
    "database is gone, entirely my fault, and I am "
    "rebuilding it row by row with my sincerest thanks "
    "for your patience."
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
