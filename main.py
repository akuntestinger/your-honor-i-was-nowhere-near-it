#!/usr/bin/env python3
"""Your Honor, I Was Nowhere Near It.

Writes one square 1024x1024 picture to entry.png in
$MAKEFUN_OUTPUT_DIR when set, else /output/entry.png: an orange tabby
in a navy bow tie sits upright with both front paws neatly together,
staring straight at the viewer with its most convincing innocent
face, beside a freshly knocked-over red coffee mug whose spill stops
before it reaches the cat. The picture is stored beside this file as
base85 text in image_data.txt and decoded with the standard library
only; the decoded image is a JPEG, which the bounty gate accepts.
"""
import base64
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "image_data.txt"), "r", encoding="ascii") as f:
        encoded = "".join(f.read().split())
    image = base64.b85decode(encoded.encode("ascii"))
    if not image.startswith(b"\xff\xd8") or len(image) > 1048576:
        raise ValueError("decoded picture is not a JPEG within the 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(image)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
