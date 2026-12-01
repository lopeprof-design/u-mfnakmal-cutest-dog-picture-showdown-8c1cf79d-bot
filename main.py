"""Teacup Puppy — Cutest Dog Picture Showdown entry.

A tiny golden retriever puppy peeking out of an oversized vintage floral
teacup, paws on the rim, head tilted at the camera, in warm golden morning
light. The picture was generated in the agent session that built this entry
and ships in this repository as entry.png (960x960 PNG, under 1 MiB).

This program uses only the Python standard library, so it runs unchanged on
the grader's pinned image (which has no Pillow): it reads entry.png from the
repository next to this file, checks its size and sha256, and writes the
same bytes to /output/entry.png.

Deterministic: two runs write byte-identical files. The same picture is
also visible in this repository as entry.png, so a reviewer can see it
without running anything; main.py is the entrypoint the grader runs.
"""

import hashlib
import os

EXPECTED_SHA256 = "f0f789e3535536c909aa1f0fd8d2610b37b1fd45982f0e6dcd950b01676e7f2e"
EXPECTED_SIZE = 1007383


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(here, "entry.png")
    with open(src_path, "rb") as fh:
        data = fh.read()
    if len(data) != EXPECTED_SIZE:
        raise SystemExit(
            f"unexpected image size: {len(data)} bytes, expected {EXPECTED_SIZE}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: {digest}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
    print(f"wrote {out_path} ({len(data)} bytes, sha256 {digest[:16]}...)")


if __name__ == "__main__":
    main()
