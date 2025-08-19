import os
import sys
import unittest

# Add the project root to the Python path to allow imports from src
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.utils.file_manager import read_phone_numbers

class TestFileManager(unittest.TestCase):

    def setUp(self):
        """Set up test files."""
        self.test_dir = "test_data"
        os.makedirs(self.test_dir, exist_ok=True)

        self.numbers_file = os.path.join(self.test_dir, "numbers.txt")
        with open(self.numbers_file, "w") as f:
            f.write("+1-555-123-4567\n")
            f.write("555-234-5678\n")

        self.empty_file = os.path.join(self.test_dir, "empty.txt")
        open(self.empty_file, "w").close()

        self.mixed_file = os.path.join(self.test_dir, "mixed.txt")
        with open(self.mixed_file, "w") as f:
            f.write("  (555) 345-6789  \n")
            f.write("\n")
            f.write("+44 20 7946 0958\n")

    def tearDown(self):
        """Clean up test files."""
        os.remove(self.numbers_file)
        os.remove(self.empty_file)
        os.remove(self.mixed_file)
        os.rmdir(self.test_dir)

    def test_read_phone_numbers_success(self):
        """Test reading a valid phone numbers file."""
        expected = ["+1-555-123-4567", "555-234-5678"]
        self.assertEqual(read_phone_numbers(self.numbers_file), expected)

    def test_read_empty_file(self):
        """Test reading an empty file."""
        self.assertEqual(read_phone_numbers(self.empty_file), [])

    def test_read_mixed_content_file(self):
        """Test reading a file with mixed content (whitespace, empty lines)."""
        expected = ["(555) 345-6789", "+44 20 7946 0958"]
        self.assertEqual(read_phone_numbers(self.mixed_file), expected)

    def test_read_non_existent_file(self):
        """Test reading a non-existent file raises FileNotFoundError."""
        with self.assertRaises(FileNotFoundError):
            read_phone_numbers("non_existent_file.txt")

if __name__ == '__main__':
    unittest.main()
