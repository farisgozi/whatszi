import cv2
import numpy as np
import os

class Detector:
    def __init__(self, templates_dir="src/vision/templates"):
        self.templates_dir = templates_dir

    def find_template(self, screenshot_path, template_name, threshold=0.8):
        """
        Finds a template image within a larger screenshot.

        Args:
            screenshot_path (str): Path to the screenshot image.
            template_name (str): The name of the template file (e.g., "agree_and_continue.png").
            threshold (float): The threshold for a successful match.

        Returns:
            A tuple (x, y) with the coordinates of the center of the found template, or None if not found.
        """
        template_path = os.path.join(self.templates_dir, template_name)

        if not os.path.exists(screenshot_path):
            raise FileNotFoundError(f"Screenshot file not found: {screenshot_path}")

        if not os.path.exists(template_path):
            raise FileNotFoundError(
                f"Template file not found: {template_path}. "
                "Please ensure the template image exists in the templates directory."
            )

        screenshot_img = cv2.imread(screenshot_path, cv2.IMREAD_UNCHANGED)
        template_img = cv2.imread(template_path, cv2.IMREAD_UNCHANGED)

        if screenshot_img is None:
            raise ValueError(f"Could not read screenshot image: {screenshot_path}")
        if template_img is None:
            raise ValueError(f"Could not read template image: {template_path}")

        screenshot_gray = cv2.cvtColor(screenshot_img, cv2.COLOR_BGR2GRAY)
        template_gray = cv2.cvtColor(template_img, cv2.COLOR_BGR2GRAY)

        # Load template with alpha channel for mask
        template_with_alpha = cv2.imread(template_path, cv2.IMREAD_UNCHANGED)
        mask = None
        if template_with_alpha is not None and len(template_with_alpha.shape) > 2 and template_with_alpha.shape[2] == 4:
            mask = template_with_alpha[:, :, 3]

        result = cv2.matchTemplate(screenshot_gray, template_gray, cv2.TM_CCOEFF_NORMED, mask=mask)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        if max_val >= threshold:
            h, w = template_gray.shape
            center_x = max_loc[0] + w // 2
            center_y = max_loc[1] + h // 2
            return (center_x, center_y)

        return None
