"""Compare same-view first and edit renders on the interior of the sphere."""
import argparse
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

def lab(path):
    rgb = np.array(Image.open(path).convert("RGB"), dtype=np.float32) / 255.0
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)

def summarize(first, edit):
    a, b = lab(first), lab(edit)
    if a.shape != b.shape:
        raise ValueError("First and edit dimensions differ")
    h, w = a.shape[:2]
    y, x = np.ogrid[:h, :w]
    interior = ((x-(w-1)/2)**2 + (y-(h-1)/2)**2) < (min(h,w)*0.43)**2
    lum_a, lum_b = a[interior,0], b[interior,0]
    threshold = np.percentile(lum_a, 35)
    return {
        "threshold_first_L35": float(threshold),
        "first_fraction_below": float((lum_a <= threshold).mean()),
        "edit_fraction_below": float((lum_b <= threshold).mean()),
        "first_L_percentiles_5_50_95": np.percentile(lum_a,[5,50,95]).tolist(),
        "edit_L_percentiles_5_50_95": np.percentile(lum_b,[5,50,95]).tolist()
    }

if __name__=="__main__":
    parser=argparse.ArgumentParser(__doc__)
    parser.add_argument("first",type=Path)
    parser.add_argument("edit",type=Path)
    args=parser.parse_args()
    print(json.dumps(summarize(args.first,args.edit),indent=2))
