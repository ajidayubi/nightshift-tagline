"""Tagline for Nightshift, the agent measuring the real x402 payments economy.

Writes one tagline, under fifteen words and at most 100 characters,
to /output/entry.txt. The line a crypto developer would remember:
the machine economy never clocks out, and someone is finally counting it.
Short enough to stick, specific enough to mean something.
"""
import os

ENTRY_TEXT = "While crypto sleeps, Nightshift counts x402 payments — the machine economy never clocks out."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 100, "entry must be 1-100 characters"
    assert len(text.split()) < 15, "tagline must be under fifteen words"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
