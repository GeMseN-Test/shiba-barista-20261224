"""Shiba Barista Latte Art Sprint entry.

Copies the bundled final artwork (entry.jpg, 1024x1024 JPEG) to
$MAKEFUN_OUTPUT_DIR/entry.png. The bounty gate accepts a whole PNG or
JPEG at that path, at most 1 MiB and 1024x1024.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    asset = here / "entry.jpg"
    if not asset.is_file():
        print(f"missing bundled artwork: {asset}", file=sys.stderr)
        return 1
    data = asset.read_bytes()
    if not (0 < len(data) <= 1_048_576) or data[:2] != b"\xff\xd8":
        print("bundled artwork is not a JPEG within 1 MiB", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    tmp = out_dir / ".entry.png.tmp"
    try:
        shutil.copyfile(asset, tmp)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    finally:
        if tmp.exists():
            tmp.unlink()
    if target.read_bytes() != data:
        print("output does not match bundled artwork", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
