"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the single entry line (112 of at most 199 characters) to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

LINE = (
    "Session expired. We remembered your password perfectly; "
    "it's everything you actually typed that we've forgotten."
)


def main() -> None:
    # Gate: the entry line must be 1-199 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} chars, limit is 199"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
