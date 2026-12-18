"""Reassemble the original TV100 recording in the published site."""
from pathlib import Path
import hashlib
import os

root = Path(__file__).resolve().parent
output = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR") or "_site") / "videos"
output.mkdir(parents=True, exist_ok=True)
digest = hashlib.sha256()
with (output / "tv100.mp4").open("wb") as video:
    for i in range(45):
        data = (root / "_tv100" / f"{i:02d}.part").read_bytes()
        digest.update(data)
        video.write(data)
if digest.hexdigest() != "61675dfd55fe8743769f515c5dc3b3bf3b98dfe43c8831816529cf42467035f6":
    raise ValueError("Incomplete TV100 recording")
