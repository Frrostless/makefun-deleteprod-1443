"""Delete prod, say please: polite one-line apology entry.

Revision 6, final-window orthogonal version: cordial
invitation. The previous champion scored weakly in
round 1, so this revision swaps the sincere restore
report for formal-ritual courtesy, picked by a
dual-judge head-to-head. Writes the line
to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "You are cordially invited to forgive me at your "
    "convenience; I deleted production, the restore is "
    "running, and hourly apologies will follow until all "
    "118 tables are home."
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
