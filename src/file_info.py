
"""Binary file inspection and SHA-256 checksum utility."""

import argparse
import hashlib
from pathlib import Path


def main():
    """Display the size and SHA-256 checksum of a file."""

    parser = argparse.ArgumentParser(
        description="Inspect a binary file and calculate its SHA-256 checksum."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the file to inspect."
    )

    args = parser.parse_args()
    file_path = Path(args.input)

    if not file_path.is_file():
        parser.error(f"File not found: {file_path}")

    try:
        data = file_path.read_bytes()
    except OSError as error:
        parser.exit(1, f"Error reading file: {error}\n")

    checksum = hashlib.sha256(data).hexdigest()

    print(f"File: {file_path.name}")
    print(f"Size: {len(data)} bytes")
    print(f"SHA-256: {checksum}")


if __name__ == "__main__":
    main()
