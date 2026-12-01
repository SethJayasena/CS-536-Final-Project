import argparse
from pathlib import Path

import numpy as np
from PIL import Image
from skimage.metrics import structural_similarity

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", required=True)
parser.add_argument("--generated", required=True)
args = parser.parse_args()

baseline = Path(args.baseline)
generated = Path(args.generated)

base_files = {p.name: p for p in baseline.glob("*.png")}
gen_files = {p.name: p for p in generated.glob("*.png")}

common = sorted(set(base_files) & set(gen_files))

if len(common) != 50000:
    raise ValueError(
        f"Expected 50000 matching images, found {len(common)}"
    )

scores = []

for i, name in enumerate(common):
    a = np.array(Image.open(base_files[name]).convert("RGB"))
    b = np.array(Image.open(gen_files[name]).convert("RGB"))

    if a.shape != b.shape:
        raise ValueError(f"Image dimensions differ: {name}")

    scores.append(
        structural_similarity(a, b, channel_axis=2, data_range=255)
    )

scores = np.array(scores)

print("\n=== SSIM Results ===")
print(f"Images: {len(scores)}")
print(f"Mean:   {scores.mean():.6f}")
print(f"Median: {np.median(scores):.6f}")
print(f"Std:    {scores.std():.6f}")
print(f"Min:    {scores.min():.6f}")
print(f"Max:    {scores.max():.6f}")
