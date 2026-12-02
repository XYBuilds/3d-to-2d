"""Decode the two shipped animations and optionally the moth output from the installed trial."""
import argparse
import hashlib
import json
from pathlib import Path
import struct

from PIL import Image


def verify_sequence(directory, prefix, size, mode):
    frames = [directory / f"{prefix}-{number:04}.png" for number in range(1, 9)]
    if sorted(directory.glob("*.png")) != frames:
        raise ValueError(f"{directory.name}: expected numbered frames 0001–0008")
    pixels = set()
    positions = []
    for frame in frames:
        with frame.open("rb") as fh:
            header = fh.read(26)
        if struct.unpack(">IIBB", header[16:26]) != (*size, 8, 6 if mode == "RGBA" else 2):
            raise ValueError(f"{frame}: header disagreement")
        with Image.open(frame) as image:
            image.verify()
        with Image.open(frame) as image:
            image.load()
            if image.mode != mode or image.size != size:
                raise ValueError(f"{frame}: unexpected decoded dimensions or channel mode")
            pixels.add(hashlib.sha256(image.tobytes()).hexdigest())
            if mode == "RGBA":
                alpha = image.getchannel("A")
                if alpha.getextrema() != (0, 255):
                    raise ValueError(f"{frame}: missing transparent background or opaque subject")
                x0, y0, x1, y1 = alpha.getbbox()
                if not (0 < x0 < x1 < image.width and 0 < y0 < y1 < image.height):
                    raise ValueError(f"{frame}: cropped subject")
                samples = alpha.tobytes()
                positions.append(round(sum(i % image.width * a for i, a in enumerate(samples)) / sum(samples), 2))
    if len(pixels) != len(frames) or any(a >= b for a, b in zip(positions, positions[1:])):
        raise ValueError("Expected different poses moving left to right in filename order")
    return dict(frames=len(frames), dimensions=size, mode=mode, alpha_centroid_x=positions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial-output", type=Path, help="Recheck the actual revised 75 percent moth export")
    args = parser.parse_args()
    examples = Path(__file__).resolve().parents[3] / "skills/render-numbered-pngs/examples"
    result = {f"{asset}/{variant}": verify_sequence(examples / asset / variant, asset, (160, 120), mode)
              for asset, variant, mode in [("koi", "opaque", "RGB"), ("koi", "cutout", "RGBA"), ("moth", "cutout", "RGBA")]}
    if args.trial_output:
        result["installed_moth"] = verify_sequence(args.trial_output, "moth", (240, 180), "RGBA")
    print(json.dumps(result, indent=2))
