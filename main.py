"""Write the entry image to /output/entry.png (1024x1024 JPEG, <=1 MiB)."""

import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.jpg"
MAX_BYTES = 1024 * 1024


def main() -> None:
    data = SOURCE.read_bytes()
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes; limit is {MAX_BYTES}")
    try:
        target = Path("/output/entry.png")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, target)
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, target)
    print(f"Wrote {len(data)} bytes to {target}")


if __name__ == "__main__":
    main()
