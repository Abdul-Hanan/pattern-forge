import numpy as np
import cv2
import os

def generate_checkerboard(width: int, height: int, cell_size: int, output_filename: str):
    """
    Generates a grayscale checkerboard pattern and saves it to an image file.

    Args:
        width (int): The width of the image in pixels.
        height (int): The height of the image in pixels.
        cell_size (int): The size of each checkerboard cell in pixels.
        output_filename (str): The name of the file to save the image to.
    """
    if not all(isinstance(arg, int) and arg > 0 for arg in [width, height, cell_size]):
        raise ValueError("Width, height, and cell_size must be positive integers.")

    # Create an empty grayscale image (0-255). np.uint8 is crucial for image data.
    # The image will be 2D: (height, width).
    image = np.zeros((height, width), dtype=np.uint8)

    # Use NumPy's ogrid to create coordinate grids efficiently.
    # y_coords will be a column vector [[0],[1],...], x_coords a row vector [[0,1,...]].
    # When used for indexing, they broadcast to full grids.
    y_coords, x_coords = np.ogrid[0:height, 0:width]

    # Calculate cell row and column indices for each pixel.
    # Integer division (//) gives the cell index for each pixel.
    cell_row_indices = y_coords // cell_size
    cell_col_indices = x_coords // cell_size

    # A cell is black (0) or white (255) based on the parity of the sum of its
    # row and column indices. (row_idx + col_idx) % 2 will alternate between 0 and 1.
    # Multiplying by 255 converts 0 to 0 (black) and 1 to 255 (white).
    checkerboard_pattern = ((cell_row_indices + cell_col_indices) % 2) * 255

    # Assign the generated pattern to the image. Ensure the dtype is np.uint8.
    image = checkerboard_pattern.astype(np.uint8)

    # Save the image using OpenCV.
    cv2.imwrite(output_filename, image)
    print(f"Checkerboard pattern saved to {output_filename}")

if __name__ == "__main__":
    # --- Configuration for the checkerboard pattern ---
    image_width = 800
    image_height = 600
    cell_pixel_size = 50
    output_image_name = "checkerboard.png"

    print(f"Generating checkerboard pattern with dimensions {image_width}x{image_height},")
    print(f"cell size {cell_pixel_size} pixels, and saving to '{output_image_name}'...")

    try:
        generate_checkerboard(image_width, image_height, cell_pixel_size, output_image_name)
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    # Verify that the file was created.
    if os.path.exists(output_image_name):
        print("\nScript finished successfully. Check the generated image file.")
    else:
        print("\nScript finished, but the output file was not found. Check for errors above.")