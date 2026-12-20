"""Write the funniest text from a mom who just learned to text.

The bounty caps the text at 120 characters on a single line; the
program validates both limits before writing ``entry.txt``. The
signed sign-off is the tell: only a brand-new texter signs a text.
"""

import os
from pathlib import Path

MAX_CHARS = 120

ENTRY = "Hi sweetie, don't tell your brother you're my favorite. Why is everyone replying?? Oh no. You're ALL my favorite. - Mom"


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
