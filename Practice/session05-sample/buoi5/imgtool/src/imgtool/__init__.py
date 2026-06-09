"""
imgtool - Image preprocessing utilities for OSS practice.

This package provides core image preprocessing functions:
- resize images and annotations
- crop images into patches
- convert JSON annotations to masks
"""

from .resize import resize_image_and_json
from .crop import crop_image
from .mask import json_to_mask

__all__ = [
    "resize_image_and_json",
    "crop_image",
    "json_to_mask",
]
