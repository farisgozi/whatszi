import os
from typing import List

def read_phone_numbers(filepath: str) -> List[str]:
    """
    Reads phone numbers from a text file.

    Args:
        filepath: The path to the text file.

    Returns:
        A list of phone numbers as strings.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    with open(filepath, 'r') as f:
        numbers = [line.strip() for line in f if line.strip()]

    return numbers
