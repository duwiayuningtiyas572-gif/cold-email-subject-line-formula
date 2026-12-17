import os
from pathlib import Path

ENTRY = """FORMULA: [Name], [number]% [leak+place]? [fix] in ≤7 days or [I pay].
Swap exact name/number/leak only; ≤56 chars, lowercase, no pitch/link/emoji/spam. No metric? Use [dated-trigger].
maya, 38% quit mobile checkout? fixed in 6 days or free.
✗'quick question' (no leak/stake)"""


def main() -> None:
    # Gate guards: 1-280 characters and fewer than 40 words in total.
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) < 40
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the character count above is the exact file.
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
