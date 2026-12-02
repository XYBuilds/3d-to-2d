"""Measure the supplied 8-bit slate preview images. Requires Pillow and NumPy."""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def measure(folder):
    images = []
    for name in ("smooth.png", "rough-before.png", "rough-wide.png"):
        with Image.open(folder / name) as image:
            if image.mode != "RGBA" or image.size != (512, 384):
                raise ValueError(f"Unexpected preview format in {name}")
            images.append(np.array(image))

    alpha = images[0][:, :, 3]
    if any(not np.array_equal(image[:, :, 3], alpha) for image in images[1:]):
        raise ValueError("Alpha silhouettes differ")
    opaque = alpha == 255
    dark_masks = [(image[:, :, 1] < 130) & opaque for image in images]
    changes = []
    for dark in dark_masks:
        # Only compare pairs inside the rock. Exclude the outline against the transparent background.
        horizontal = (dark[:, 1:] != dark[:, :-1]) & opaque[:, 1:] & opaque[:, :-1]
        vertical = (dark[1:, :] != dark[:-1, :]) & opaque[1:, :] & opaque[:-1, :]
        changes.append(int(horizontal.sum() + vertical.sum()))
    widths = [int(mask.sum()) for mask in dark_masks]
    lost_shadow = int((dark_masks[1] & ~dark_masks[2]).sum())
    if changes[1] <= changes[0] or widths[2] <= widths[1] or lost_shadow:
        raise ValueError(
            "Expected a more irregular boundary, then a strict expansion of its dark region"
        )
    return {
        "size": [512, 384],
        "opaque_pixels": int(opaque.sum()),
        "same_alpha": True,
        "classification": "Fully opaque, 8-bit green channel < 130",
        "dark_pixels": widths,
        "dark_percent": [round(100 * n / opaque.sum(), 3) for n in widths],
        "interior_boundary_edges": changes,
        "dark_pixels_that_became_light": lost_shadow,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    print(json.dumps(measure(parser.parse_args().folder), indent=2))
