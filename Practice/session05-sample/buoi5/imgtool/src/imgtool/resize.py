import os
import json
from PIL import Image


def resize_image_and_json(
    image_path: str,
    json_path: str,
    output_dir: str,
    target_width: int,
):
    """
    Resize image and update annotation points accordingly.
    """
    os.makedirs(output_dir, exist_ok=True)

    with open(json_path, "r") as f:
        data = json.load(f)

    image = Image.open(image_path)
    orig_w, orig_h = image.size

    scale = target_width / orig_w
    new_w = target_width
    new_h = int(orig_h * scale)

    resized = image.resize((new_w, new_h))
    resized.save(os.path.join(output_dir, os.path.basename(image_path)))

    data["imageWidth"] = new_w
    data["imageHeight"] = new_h

    for shape in data.get("shapes", []):
        shape["points"] = [
            [p[0] * scale, p[1] * scale] for p in shape["points"]
        ]

    with open(os.path.join(output_dir, os.path.basename(json_path)), "w") as f:
        json.dump(data, f, indent=2)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Resize image and JSON annotation")
    parser.add_argument("input_dir")
    parser.add_argument("output_dir")
    parser.add_argument("width", type=int)

    args = parser.parse_args()

    for f in os.listdir(args.input_dir):
        if f.endswith(".json"):
            json_path = os.path.join(args.input_dir, f)
            img_path = os.path.join(args.input_dir, f.replace(".json", ".JPG"))

            if os.path.exists(img_path):
                resize_image_and_json(
                    img_path, json_path, args.output_dir, args.width
                )
