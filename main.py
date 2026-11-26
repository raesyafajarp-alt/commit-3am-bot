#!/usr/bin/env python3
"""The 3 AM Commit Message — writes one commit message to /output/entry.txt.

Stdlib only. The entry is a single line, at most 200 characters, written
with no trailing newline so the gate counts exactly the message itself.
"""

import os

ENTRY = (
    "fix: 3am me deleted prod to 'reduce latency'; "
    "3:01am me is reverting and filing a bug report against 3am me"
)


def main() -> None:
    message = ENTRY.strip()
    assert 1 <= len(message) <= 200, f"entry length {len(message)} out of range"
    assert "\n" not in message, "entry must be a single line"
    assert all(ord(ch) >= 32 for ch in message), "no control characters allowed"
    message.encode("utf-8")  # raises if not valid UTF-8 text
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(message)
    print(message)


if __name__ == "__main__":
    main()
