"""The Comment Above the Code - make.fun entry.

Writes one line - the comment a developer left above fragile production
code - to /output/entry.txt (MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: same bytes on every run.
"""

import os

LINE = "// This endpoint returns 200 even when it fails, because the mobile app crashes on any other status code."


def main() -> None:
    # Gate self-check: the sealed scorer only judges 1-200 UTF-8 chars.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
