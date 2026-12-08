"""One sentence that makes a stranger smile.

Writes one sentence to /output/entry.txt: a small everyday scene — a
barista misspelling a name, a laugh, three strangers' mornings fixed —
that ends by handing the whole day to the stranger, with a joke they
cannot return. Standard library only.
"""

import os
import sys

LINE = (
    "The barista spelled your name wrong again, but the way you laughed "
    "about it just fixed three strangers\u2019 mornings \u2014 "
    "congratulations, today is officially yours, and no, you can\u2019t "
    "return it."
)


def main() -> int:
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 280:
        print(f"line is {len(LINE)} chars, must be 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("line must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("line must be exactly one sentence", file=sys.stderr)
        return 1
    if "://" in LINE or LINE.startswith("http") or "0x" in LINE:
        print("line must not contain a link or a wallet address",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
