"""Doomsday-prediction entry writer.

Builds the contest submission file for make.fun Wave B, field 18.
The entry line is frozen text: it is written exactly as given, with no
trailing newline and no extra whitespace of any kind.
"""

import os
from pathlib import Path

ENTRY = "The world ends on a Tuesday, because the universe runs on a weekday schedule and even the apocalypse respects office hours."

OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_UTF8_BYTES = 123
MAX_CHARS = 140


def main() -> None:
    # The submission must carry real text, not an empty or blank line.
    assert ENTRY, "submission line is empty"
    # Leading or trailing spaces/tabs would change the entry, so reject them.
    assert ENTRY == ENTRY.strip(), "submission line has leading or trailing whitespace"
    # A single-line entry only: no line breaks anywhere inside the text.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "submission line contains a line break (newline or carriage return) and must stay on one line"
    # Contest cap on length, measured in characters.
    assert len(ENTRY) <= MAX_CHARS, f"submission line is {len(ENTRY)} chars, over the {MAX_CHARS}-char cap"
    # Exact byte size in UTF-8, so the file content is pinned down precisely.
    payload = ENTRY.encode("utf-8")
    assert len(payload) == EXPECTED_UTF8_BYTES, (
        f"submission line encodes to {len(payload)} UTF-8 bytes, expected {EXPECTED_UTF8_BYTES}"
    )

    # Write the raw bytes only: no newline is appended at the end.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and compare it byte for byte with the entry.
    reread = OUTPUT_PATH.read_bytes()
    assert reread == payload, "file on disk differs from the submission line byte for byte"
    assert len(reread) == EXPECTED_UTF8_BYTES, (
        f"file on disk is {len(reread)} bytes, expected {EXPECTED_UTF8_BYTES}"
    )

    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars, {len(reread)} bytes, mode 0644)")
    print(f"Verified byte-for-byte: {reread.decode('utf-8')}")


if __name__ == "__main__":
    main()
