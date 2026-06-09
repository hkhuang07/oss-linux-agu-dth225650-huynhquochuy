import os
from PIL import Image
from typing import Tuple


def crop_image(
    image_path: str,
    output_dir: str,
    crop_size: Tuple[int, int],
    stride: Tuple[int, int] | None = None,
) -> int:
    """
    Crop an image into patches.

    Returns:
        Number of cropped images
    """
    os.makedirs(output_dir, exist_ok=True)

    image = Image.open(image_path).convert("RGB")
    width, height = image.size

    crop_w, crop_h = crop_size
    stride_w, stride_h = stride if stride else crop_size

    count = 0
    row = 0

    for top in range(0, height - crop_h + 1, stride_h):
        col = 0
        for left in range(0, width - crop_w + 1, stride_w):
            box = (left, top, left + crop_w, top + crop_h)
            patch = image.crop(box)

            name = os.path.splitext(os.path.basename(image_path))[0]
            filename = f"{name}_{row}_{col}.jpg"
            patch.save(os.path.join(output_dir, filename))

            count += 1
            col += 1
        row += 1

    return count


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Crop image into patches")
    parser.add_argument("image")
    parser.add_argument("output_dir")
    parser.add_argument("--size", type=int, required=True)

    args = parser.parse_args()
    n = crop_image(args.image, args.output_dir, (args.size, args.size))
    print(f"Cropped {n} patches")
