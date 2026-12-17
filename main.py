"""Write the group-chat argument ender entry to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "Pause: whoever messages next becomes my emergency contact "
    "and must explain this entire chat to my mother."
)


def main() -> None:
    # Gate: at most 280 characters and at most 25 words.
    assert "\n" not in TEXT
    assert len(TEXT) <= 280, len(TEXT)
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
