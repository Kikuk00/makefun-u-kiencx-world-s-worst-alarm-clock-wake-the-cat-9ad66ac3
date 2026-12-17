#!/usr/bin/env python3
"""1 Megaphone, 1 Drum, 2 Alarm Clocks, 0 Eyes Open: The Paw Stays on Snooze

A make.fun image-bounty entry: a storybook watercolor gag about the
world's worst alarm clock and the cat it can never wake.

The picture (1024x1024, no text, numerals, or logos anywhere in frame):

* A huge orange cat sprawls belly-up across the bed, eyes sealed shut,
  earmuffs clamped on as a second lock against the morning.
* One paw stays planted, with total commitment, on the snooze button of
  the small twin-bell alarm clock beside it.
* Facing this immovable object is an exhausted anthropomorphic
  alarm-clock character, sweating and shouting through a red megaphone
  while stomping a drum -- one megaphone, one drum, and two alarm clocks
  in total, against zero open eyes. The paw stays on snooze.

Approach: the artwork ships as ``entry.png`` beside this script (JPEG
bytes under a .png name, exactly as generated). This program is a thin,
deterministic delivery step: it reads that payload, verifies it against
a pinned byte count and SHA-256 so a corrupted or swapped image fails
loudly instead of submitting silently, and writes the verified bytes to
``/output/entry.png``.

Output-directory rules: ``MAKEFUN_OUTPUT_DIR`` wins if set, then
``OUTPUT_DIR``, else ``/output``. The directory is created if needed.
Nothing is ever written beside the script -- the grader mounts the repo
read-only, so the only writable target is the output directory.

Python 3.13, standard library only, no network, no randomness.
"""

import hashlib
import os
import sys
from pathlib import Path

EXPECTED_SHA256 = "f1a34ae0962134f884f773eb815e5b12c8aaf7a3aa811da213a791d1a16b1d26"
EXPECTED_BYTES = 280701


def output_dir() -> Path:
    """Return the directory the entry image must be written to."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    try:
        payload = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read payload {source}: {exc}", file=sys.stderr)
        return 1

    if len(payload) != EXPECTED_BYTES:
        print(
            f"error: refusing to deliver a corrupted or swapped image: "
            f"payload is {len(payload)} bytes, expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1

    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"error: payload sha256 mismatch: got {digest}, "
            f"expected {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        return 1

    target_dir = output_dir()
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass

    target = target_dir / "entry.png"
    try:
        target.write_bytes(payload)
    except OSError as exc:
        print(f"error: cannot write output {target}: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(payload)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
