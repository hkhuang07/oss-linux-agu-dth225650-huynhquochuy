import os
import json
from PIL import Image, ImageDraw
from typing import List


def json_to_mask(
    input_dir: str,
    output_dir: str,
    labels: List[str],
) -> int:
    """
    Convert JSON annotations (LabelMe format) to mask images.

    Args:
        input_dir: Directory containing JSON files
        output_dir: Directory to save mask images
        labels: List of labels to include in mask

    Returns:
        Number of masks created
    """
    os.makedirs(output_dir, exist_ok=True)

    json_files = [f for f in os.listdir(input_dir) if f.endswith(".json")]
    count = 0

    for json_file in json_files:
        json_path = os.path.join(input_dir, json_file)
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        width = data["imageWidth"]
        height = data["imageHeight"]

        mask = Image.new("L", (width, height), 0)
        draw = ImageDraw.Draw(mask)

        for shape in data.get("shapes", []):
            label = shape.get("label")
            points = shape.get("points")

            if label in labels:
                polygon = [tuple(p) for p in points]
                draw.polygon(polygon, fill=labels.index(label) + 1)

        name = os.path.splitext(json_file)[0]
        mask.save(os.path.join(output_dir, f"{name}.png"))
        count += 1

    return count


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Convert JSON to mask images")
    parser.add_argument("input_dir")
    parser.add_argument("output_dir")
    parser.add_argument("--labels", nargs="+", required=True)

    args = parser.parse_args()
    n = json_to_mask(args.input_dir, args.output_dir, args.labels)
    print(f"Created {n} mask images")
