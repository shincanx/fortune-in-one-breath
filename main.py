"""Fortune in One Breath entry.

Writes one fortune-cookie line for a human living in 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, no network, no input files.
"""

import os

LINE = "Close the loudest tab first; quiet is where the next good year begins."


def main() -> None:
    # Gate: /output/entry.txt must be 1-80 UTF-8 characters, one sentence.
    # Craft pick: the "loudest tab" image beat the plainer drafts in the
    # TokenRouter ranking — concrete, screen-life specific, generous not scolding.
    text = LINE.strip()
    assert 1 <= len(text) <= 80, f"entry is {len(text)} chars, gate is 1-80"
    assert "\n" not in text and text.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
