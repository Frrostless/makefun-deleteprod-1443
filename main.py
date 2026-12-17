"""Delete prod, say please: polite one-line apology entry.

Revision 5 of 5, champion: 4.2 million rows. Five
finalists picked from a 20-candidate pool across six
premise clusters, this champion last. Writes the line
to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "Thank you for your patience, and I am so sorry: I "
    "deleted production, the 02:00 backup is already "
    "restoring, and I will not log off until the last of "
    "your 4.2 million rows is back where it belongs."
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
