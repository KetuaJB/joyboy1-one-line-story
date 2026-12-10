#!/usr/bin/env python3
"""One Line, One Whole Story (Akun 1 / @joyboy1).

Writes one line holding a complete tiny story to /output/entry.txt.

The story's arc: Mara (character) has set a second plate for her dead
husband every night for forty years; tonight she eats from it herself
(the turn), and his favourite soup finally tastes like hers (the ending
lands — the grief ritual becomes her own life again).
"""

import os

STORY = (
    "For forty years Mara set a second plate for her dead husband; "
    "tonight she ate from it herself, and his favourite soup "
    "finally tasted like hers."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
    # not only white space, and a single line.
    assert 1 <= len(STORY) <= 240, "entry must be 1-240 characters"
    assert "\n" not in STORY.strip(), "entry must be one line"
    assert STORY.strip(), "entry must not be only white space"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
