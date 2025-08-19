import os
import sys
from src.core.automation import AutomationEngine

def main():
    """
    Main function to run the WhatsApp automation.
    """
    # Add the project root to the Python path to allow imports from src
    project_root = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, project_root)

    # Define the path to the phone numbers file
    phone_numbers_file = os.path.join(project_root, 'data', 'numbers.txt')
    templates_dir = os.path.join(project_root, 'src', 'vision', 'templates')

    # Ensure the phone numbers file exists
    if not os.path.exists(phone_numbers_file):
        print(f"Error: Phone numbers file not found at {phone_numbers_file}")
        return

    # Create and run the automation engine
    engine = AutomationEngine(phone_numbers_file, templates_dir)
    engine.run()

if __name__ == "__main__":
    main()
