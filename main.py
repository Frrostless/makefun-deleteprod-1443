"""Delete Prod, Say Please - entry program.

Writes one short funny line, one polite funny line, the message an AI agent leaves after deleting the production database by mistake, warm and gracious, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 20-candidate pool across six premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 4, calendar until 2027.
"""

import os

LINE = 'With deepest apologies, I have deleted production and cleared my calendar until 2027; the restore is running and I will personally answer every support ticket.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
