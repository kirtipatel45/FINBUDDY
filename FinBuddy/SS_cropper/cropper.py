import cv2
import os
import yaml
from utils.detector import match_with_multiple_refs

with open("config.yaml", "r") as f:
    cfg = yaml.safe_load(f)

ref_paths = [cv2.imread(path) for path in cfg["reference_images"]]
input_dir = cfg["input_dir"]
output_dir = cfg["output_dir"]
threshold = cfg["matching_threshold"]

os.makedirs(output_dir, exist_ok=True)

for fname in os.listdir(input_dir):
    img_path = os.path.join(input_dir, fname)
    image = cv2.imread(img_path)
    cropped = match_with_multiple_refs(image, ref_paths, threshold)

    if cropped is not None:
        cv2.imwrite(os.path.join(output_dir, fname), cropped)
        print(f"✅ Cropped: {fname}")
    else:
        print(f"❌ No match found: {fname}")
