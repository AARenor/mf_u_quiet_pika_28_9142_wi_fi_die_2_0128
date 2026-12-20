"""Write one short make.fun entry sentence to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "When the Wi-Fi dies, I tell the children the router has gone to live on a farm and hide the blinking lights."


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(raw)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
