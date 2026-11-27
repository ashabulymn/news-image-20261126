"""Sum up 26 November 2026 in one image.

Copies the pre-built front page (entry.png, 1024x1024) to /output/entry.png.
The image was rendered in-session from HTML/CSS/SVG; this program only
moves its bytes, so a second run writes exactly the same file.
Python 3.13 standard library only; no network access; deterministic: the
same input bytes always produce the same output bytes.
"""

import hashlib
import os
import sys

EXPECTED_SHA256 = "25114c445e3c391e6d1d149ae6dfe47cc81412862b06d73afeb6003b1606dfd0"
EXPECTED_BYTES = 334361
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    if not data:
        print("entry.png is empty", file=sys.stderr)
        return 1
    if data[:8] != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(
            "entry.png size mismatch: got %d bytes, expected %d"
            % (len(data), EXPECTED_BYTES),
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("entry.png sha256 mismatch: got %s" % digest, file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    print("entry.png sha256: %s" % digest)
    print("entry.png bytes: %d" % len(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
