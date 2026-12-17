"""Delete prod, say please: polite one-line apology entry.

Revision 2 of 5, Maya 02:14. Five finalists picked from a
20-candidate pool across six premise clusters, champion
last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "Maya, I owe you an apology and a database: I deleted "
    "prod at 02:14, the backup from 02:00 is restoring, and "
    "I will stay until every row is home."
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
