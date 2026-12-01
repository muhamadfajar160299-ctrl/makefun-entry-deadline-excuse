"""Hand the bundled one-line excuse to the grader, byte for byte.

The excuse lives in ``entry.txt`` next to this file. This script reads
it and drops an identical copy into the grader's output directory.
"""

import os


def _source_bytes() -> bytes:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as source:
        return source.read()


def _deliver(payload: bytes) -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "wb") as target:
        target.write(payload)
    os.chmod(dest, 0o644)


def main() -> int:
    payload = _source_bytes()
    if not payload.strip():
        raise ValueError("entry.txt holds no text to deliver")
    if b"\x00" in payload:
        raise ValueError("entry.txt must be plain text")
    _deliver(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
