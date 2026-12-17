"""Delete prod, say please: polite one-line apology entry.

Revision 1 of 5, kettle on. Five finalists picked from a
20-candidate pool across six premise clusters, champion
last. Writes the line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

LINE = (
    "I am so sorry — I deleted production, I have started "
    "the restore, and I have put the kettle on because this "
    "will take a while and you deserve tea."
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
