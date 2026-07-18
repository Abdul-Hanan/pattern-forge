# Pattern Forge

Generates and saves custom grayscale checkerboard patterns to an image file.

## Description

This project provides a simple Python script to create and export a grayscale checkerboard image. You can specify the desired image resolution and the size of individual checkerboard cells. The output is saved directly to a file, making it suitable for headless server environments or automated workflows where a display is not available.

## Requirements

The script requires the following Python packages:
- `numpy`
- `opencv-python` (for efficient image processing and saving)

## Installation

1.  Ensure you have Python 3 installed.
2.  Install the required packages using pip:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To generate a checkerboard image, simply run the `main.py` script:

```bash
python main.py
```

By default, the script will generate an 800x600 pixel grayscale checkerboard with 50x50 pixel cells and save it as `checkerboard.png` in the same directory.

You can modify the `image_width`, `image_height`, `cell_pixel_size`, and `output_image_name` variables directly in `main.py` to customize the output:

```python
# main.py configuration example
image_width = 1024
image_height = 768
cell_pixel_size = 32
output_image_name = "custom_checkerboard.png"
```