import argparse
import sys
from pathlib import Path

from imgtool import (
    resize_image_and_json,
    crop_image,
    json_to_mask,
)


def cmd_resize(args):
    input_dir = Path(args.input)
    output_dir = Path(args.output)

    if not input_dir.exists():
        print(f"Input directory not found: {input_dir}")
        sys.exit(1)

    count = 0
    for json_file in input_dir.glob("*.json"):
        image_file = json_file.with_suffix(".JPG")
        if image_file.exists():
            resize_image_and_json(
                image_path=str(image_file),
                json_path=str(json_file),
                output_dir=str(output_dir),
                target_width=args.width,
            )
            count += 1

    print(f"Resized {count} image/json pairs")


def cmd_crop(args):
    image_path = Path(args.image)
    output_dir = Path(args.output)

    if not image_path.exists():
        print(f"Image not found: {image_path}")
        sys.exit(1)

    stride = (args.stride, args.stride) if args.stride else None

    n = crop_image(
        image_path=str(image_path),
        output_dir=str(output_dir),
        crop_size=(args.size, args.size),
        stride=stride,
    )

    print(f"Cropped {n} patches from {image_path.name}")


def cmd_mask(args):
    input_dir = Path(args.input)
    output_dir = Path(args.output)

    if not input_dir.exists():
        print(f"Input directory not found: {input_dir}")
        sys.exit(1)

    n = json_to_mask(
        input_dir=str(input_dir),
        output_dir=str(output_dir),
        labels=args.labels,
    )

    print(f"Created {n} mask images")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="imgtool",
        description="Image preprocessing CLI tool (resize, crop, mask)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # ===== resize =====
    resize_parser = subparsers.add_parser(
        "resize", help="Resize images and JSON annotations"
    )
    resize_parser.add_argument("--input", required=True, help="Input directory")
    resize_parser.add_argument("--output", required=True, help="Output directory")
    resize_parser.add_argument(
        "--width", type=int, required=True, help="Target image width"
    )
    resize_parser.set_defaults(func=cmd_resize)

    # ===== crop =====
    crop_parser = subparsers.add_parser(
        "crop", help="Crop an image into patches"
    )
    crop_parser.add_argument("--image", required=True, help="Input image path")
    crop_parser.add_argument("--output", required=True, help="Output directory")
    crop_parser.add_argument(
        "--size", type=int, required=True, help="Crop size (square)"
    )
    crop_parser.add_argument(
        "--stride", type=int, help="Stride (default = crop size)"
    )
    crop_parser.set_defaults(func=cmd_crop)

    # ===== mask =====
    mask_parser = subparsers.add_parser(
        "mask", help="Convert JSON annotations to mask images"
    )
    mask_parser.add_argument("--input", required=True, help="Input JSON directory")
    mask_parser.add_argument("--output", required=True, help="Output directory")
    mask_parser.add_argument(
        "--labels",
        nargs="+",
        required=True,
        help="List of labels to include in mask",
    )
    mask_parser.set_defaults(func=cmd_mask)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
