#!/usr/bin/env python3
"""The One Reply That Ends Any Group Chat Argument — write the entry to /output/entry.txt.

Deterministic, standard-library only, no network access. The entry is
UTF-8, 1 line(s), within the 1-280 character gate and
the 25-word limit.
"""

import os
from pathlib import Path

TEXT = 'Pause: whoever messages next becomes my emergency contact and must explain this entire chat to my mother.'


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    assert len(TEXT.split()) <= 25
    assert TEXT.count("\n") == 0
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
