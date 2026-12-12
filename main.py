#!/usr/bin/env python3
"""Deliver the fridge-at-3am entry image to its destination.

The picture ships next to this script, so nothing is fetched or rebuilt
at run time. Before copying, the script confirms the shipped file still
matches its recorded fingerprint; the copy then lands at
/output/entry.png unless a different destination is passed along.
"""

import hashlib
import shutil
import sys
from pathlib import Path

EXPECTED_SHA256 = "be944a02c605fb46d6b7afa31b9b05ae74a2abb6ca20a724a57738570a777b1b"
DEFAULT_DESTINATION = Path("/output/entry.png")


def fingerprint(path):
    """Return the SHA-256 hex digest of the file at ``path``."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv):
    source = Path(__file__).resolve().parent / "entry.png"
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_DESTINATION

    actual = fingerprint(source)
    if actual != EXPECTED_SHA256:
        raise SystemExit(
            f"entry.png fingerprint mismatch: expected {EXPECTED_SHA256}, got {actual}"
        )

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"fridge-at-3am: entry image written to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
