import os
import cv2
import numpy as np


class TableDetector:
    """
    Table detector.

    Current version:
    - Accepts RGB / RGBA / Grayscale images.
    - Stores the processed page as the table.
    - Safe for all image formats.
    """

    def __init__(self):
        self.table = None

    def load_image(self, image):
        """Convert PIL image to NumPy array."""

        if isinstance(image, np.ndarray):
            return image

        return np.array(image)

    def preprocess(self, image):
        """
        Convert image to binary.

        Safe for:
        - RGB
        - RGBA
        - Grayscale
        """

        if len(image.shape) == 2:
            gray = image

        elif image.shape[2] == 4:
            gray = cv2.cvtColor(image, cv2.COLOR_RGBA2GRAY)

        else:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

        _, binary = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

        return binary

    def crop_table(self, image):
        """
        Current implementation.

        Since every attendance sheet follows the same layout,
        we keep the complete processed page.

        Later this function can crop a fixed region if required.
        """

        print("\n========== TABLE DETECTOR ==========")

        image = self.load_image(image)

        print("Image Shape :", image.shape)

        self.table = image

        print("Table stored successfully.")

        return image

    def save(self, output_folder):
        """
        Save table image.
        """

        if self.table is None:
            print("No table image available.")
            return

        os.makedirs(output_folder, exist_ok=True)

        filepath = os.path.join(
            output_folder,
            "table_detected.png"
        )

        success = cv2.imwrite(filepath, self.table)

        if success:
            print("✅ Table saved successfully.", filepath)
        else:
            print("❌ Failed to save image.")