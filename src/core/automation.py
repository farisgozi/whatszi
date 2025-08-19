import os
from src.utils.adb_controller import AdbController
from src.utils.file_manager import read_phone_numbers
from src.vision.detector import Detector

class AutomationEngine:
    def __init__(self, phone_numbers_file, templates_dir="src/vision/templates"):
        self.adb = AdbController()
        self.detector = Detector(templates_dir)
        self.phone_numbers_file = phone_numbers_file
        self.phone_numbers = []

    def setup(self):
        """
        Initial setup for the automation engine.
        """
        self.phone_numbers = read_phone_numbers(self.phone_numbers_file)
        print(f"Loaded {len(self.phone_numbers)} phone numbers.")

    def run(self):
        """
        Runs the main automation loop.
        """
        self.setup()
        print("Starting automation...")

        # For now, we just try to find a template on the current screen
        # In a real scenario, this would loop through numbers and registration steps

        print("Taking a screenshot...")
        try:
            screenshot_path = self.adb.take_screenshot()
            print(f"Screenshot saved to: {screenshot_path}")

            # We need a template to test the detector.
            # The user must provide this file.
            template_name = "agree_and_continue.png"
            print(f"Searching for template: {template_name}")

            location = self.detector.find_template(screenshot_path, template_name)

            if location:
                print(f"Template '{template_name}' found at coordinates: {location}")
                # Here we would add logic to click at the location
            else:
                print(f"Template '{template_name}' not found.")

        except FileNotFoundError as e:
            print(f"Error: {e}")
            print("Please ensure that the template file exists and that ADB is functioning correctly.")
        except RuntimeError as e:
            print(f"An ADB error occurred: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
