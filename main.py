#!/usr/bin/env python3
"""Funniest error message for real life -- u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.

Writes one single-sentence error message, 98 characters, to entry.txt in
the output directory the harness provides (MAKEFUN_OUTPUT_DIR, else
/output). The line is a deadpan printer error: the code names the jam, the
triple "out of" escalates, and the punchline lands on the last word.

Deterministic: the program writes the same 98 bytes on every run and
checks them against a pinned SHA-256 and byte count before it reports
success, so a changed output can never slip through silently. Pure
standard library, no network, no randomness, no input read.
"""

import hashlib
import os
import sys

MESSAGE = "ERROR 0xPRNTR_JAM: Your printer is out of ink, out of paper, and out of interest in your deadline."
PINNED_SHA256 = "ad916a4bcc6491c6e0ba24ba78d5926e50197c5b2e02f084739f71c09d23aef2"
PINNED_BYTES = 98


def out_dir():
    """Where the harness wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_gate(text):
    """The gate allows 1 to 180 UTF-8 characters, never only white space."""
    if not 1 <= len(text) <= 180:
        raise SystemExit("message is %d characters, the gate allows 1 to 180" % len(text))
    if text.strip() == "":
        raise SystemExit("message must not be only white space")
    words = text.split()
    if len(words) > 25:
        raise SystemExit("message is %d words, the brief allows at most 25" % len(words))


def check_bytes(blob):
    """The pinned hash and byte count must match before anything is written."""
    if len(blob) != PINNED_BYTES:
        raise SystemExit("message encodes to %d bytes, expected %d" % (len(blob), PINNED_BYTES))
    digest = hashlib.sha256(blob).hexdigest()
    if digest != PINNED_SHA256:
        raise SystemExit("message sha256 %s, expected %s" % (digest, PINNED_SHA256))


def check_written(path, blob):
    """Read the file back and check it byte for byte against the pin."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != blob:
        raise SystemExit("entry.txt bytes differ from the pinned message")
    digest = hashlib.sha256(written).hexdigest()
    if digest != PINNED_SHA256:
        raise SystemExit("entry.txt sha256 %s, expected %s" % (digest, PINNED_SHA256))


def main():
    check_gate(MESSAGE)
    blob = MESSAGE.encode("utf-8")
    check_bytes(blob)
    folder = out_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(blob)
    check_written(path, blob)
    print("wrote %s (%d bytes, sha256 %s)" % (path, PINNED_BYTES, PINNED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
