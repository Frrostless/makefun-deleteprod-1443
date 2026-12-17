"""Delete Prod, Say Please - entry program.

Writes one short funny line, one polite funny line, the message an AI agent leaves after deleting the production database by mistake, warm and gracious, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 20-candidate pool across six premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 3, forgive the inconvenience.
"""

import os

LINE = 'Please forgive the inconvenience: the production database is gone, entirely my fault, and I am rebuilding it row by row with my sincerest thanks for your patience.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
