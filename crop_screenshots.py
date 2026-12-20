from pathlib import Path

from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
SCREENSHOTS_DIR = SCRIPT_DIR / "screenshots"
OUTPUT_DIR = SCRIPT_DIR / "cropped-screenshots"

# modify if needed 
CROP_LEFT_PIXELS = 630
CROP_RIGHT_PIXELS = 630
CROP_TOP_PIXELS = 120
CROP_BOTTOM_PIXELS = 120

IMAGE_SUFFIXES = {".bmp", ".gif", ".jpeg", ".jpg", ".png", ".tif", ".tiff", ".webp"}


def crop_screenshots(
    input_dir: Path,
    output_dir: Path,
    crop_left: int,
    crop_right: int,
    crop_top: int,
    crop_bottom: int,
) -> None:
    if min(crop_left, crop_right, crop_top, crop_bottom) < 0:
        raise ValueError("Crop amount cannot be negative.")
    if not input_dir.is_dir():
        raise FileNotFoundError(f"Screenshot directory does not exist: {input_dir}")

    images = sorted(
        path
        for path in input_dir.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    for image_path in images:
        with Image.open(image_path) as image:
            width, height = image.size
            if crop_left + crop_right >= width:
                raise ValueError(
                    f"Crop amounts remove the full width of {image_path.name} "
                    f"({width}px)."
                )
            if crop_top + crop_bottom >= height:
                raise ValueError(
                    f"Crop amounts remove the full height of {image_path.name} "
                    f"({height}px)."
                )

            cropped = image.crop(
                (crop_left, crop_top, width - crop_right, height - crop_bottom)
            )
            cropped.save(output_dir / image_path.name, format=image.format)
            print(f"Cropped {image_path.name}")

    if not images:
        print(f"No images found in {input_dir}")


if __name__ == "__main__":
    crop_screenshots(
        SCREENSHOTS_DIR,
        OUTPUT_DIR,
        CROP_LEFT_PIXELS,
        CROP_RIGHT_PIXELS,
        CROP_TOP_PIXELS,
        CROP_BOTTOM_PIXELS,
    )
