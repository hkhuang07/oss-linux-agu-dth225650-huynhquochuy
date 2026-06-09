import json
from pathlib import Path

from imgtool import (
    resize_image_and_json,
    crop_image,
    json_to_mask,
)


def test_import_package():
    """
    Kiểm tra package imgtool import được
    """
    import imgtool
    assert imgtool is not None


def test_crop_image(tmp_path):
    """
    Test crop ảnh cơ bản
    """
    from PIL import Image

    # Tạo ảnh giả
    img = Image.new("RGB", (100, 100), color="white")
    img_path = tmp_path / "test.jpg"
    img.save(img_path)

    output_dir = tmp_path / "out"

    n = crop_image(
        image_path=str(img_path),
        output_dir=str(output_dir),
        crop_size=(50, 50),
    )

    assert n == 4
    assert len(list(output_dir.glob("*.jpg"))) == 4


def test_resize_image_and_json(tmp_path):
    """
    Test resize ảnh + JSON annotation
    """
    from PIL import Image

    # Tạo ảnh giả
    img = Image.new("RGB", (100, 50), color="white")
    img_path = tmp_path / "test.JPG"
    img.save(img_path)

    # Tạo JSON giả
    json_data = {
        "imageWidth": 100,
        "imageHeight": 50,
        "shapes": [
            {
                "label": "object",
                "points": [[10, 10], [20, 20]]
            }
        ],
    }

    json_path = tmp_path / "test.json"
    with open(json_path, "w") as f:
        json.dump(json_data, f)

    output_dir = tmp_path / "out"

    resize_image_and_json(
        image_path=str(img_path),
        json_path=str(json_path),
        output_dir=str(output_dir),
        target_width=50,
    )

    # Kiểm tra output tồn tại
    assert (output_dir / "test.JPG").exists()
    assert (output_dir / "test.json").exists()

    # Kiểm tra kích thước mới
    resized = Image.open(output_dir / "test.JPG")
    assert resized.size[0] == 50


def test_json_to_mask(tmp_path):
    """
    Test chuyển JSON -> mask
    """
    json_data = {
        "imageWidth": 50,
        "imageHeight": 50,
        "shapes": [
            {
                "label": "WeedyRice",
                "points": [[10, 10], [20, 10], [20, 20], [10, 20]],
            }
        ],
    }

    input_dir = tmp_path / "input"
    output_dir = tmp_path / "output"
    input_dir.mkdir()

    json_path = input_dir / "sample.json"
    with open(json_path, "w") as f:
        json.dump(json_data, f)

    n = json_to_mask(
        input_dir=str(input_dir),
        output_dir=str(output_dir),
        labels=["WeedyRice"],
    )

    assert n == 1
    assert len(list(output_dir.glob("*.png"))) == 1
