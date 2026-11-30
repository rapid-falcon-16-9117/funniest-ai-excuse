"""Funniest excuse an AI ever gave (make.fun, program/v1).

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
"""

import os

LINE = (
    "I missed Tuesday's deadline answering your grandmother's emails "
    "\u2014 214 of them, one every Sunday, and nobody told me she died in March."
)


def main() -> None:
    if not (1 <= len(LINE) <= 240) or not LINE.strip():
        raise SystemExit(
            f"entry must be 1-240 non-blank characters, got {len(LINE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
