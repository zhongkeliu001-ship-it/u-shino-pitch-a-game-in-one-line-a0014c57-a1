#!/usr/bin/env python3
"""One-line game pitch to a publisher — a1 entry.

Writes one fixed pitch line for an original game idea to
/output/entry.txt, with no arguments and no input files. Output is a
single UTF-8 line without a trailing newline; the run is fully
deterministic and needs nothing beyond the standard library.
"""

import os
import tempfile

ENTRY = "DEADLINE: a roguelike where you play the build server. Every deploy you survive, the code gets stranger and the on-call phone gets louder."


MAX_LEN = 140  # gate: 1 to 140 characters, single line, UTF-8


def validate(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    too_long = len(text) > MAX_LEN
    if too_long:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_LEN} limit"
        )


def main():
    validate(ENTRY)
    target_dir = "/output"
    target_path = os.path.join(target_dir, "entry.txt")
    os.makedirs(target_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=target_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fp:
            fp.write(ENTRY)
        # Atomically move the complete temp file over the destination.
        os.replace(tmp_path, target_path)
        # mkstemp creates 0600; the grader reads as another user, so 0644 is required.
        os.chmod(target_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
