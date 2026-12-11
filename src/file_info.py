
"""Binary file inspection and SHA-256 verification utility."""

import argparse
import hashlib
from pathlib import Path


def main():
    """Inspect a file and optionally verify its SHA-256 checksum."""
    parser = argparse.ArgumentParser(
        description="Inspect a binary file and verify its integrity."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the file to inspect."
    )

    parser.add_argument(
        "--verify",
        help="Expected SHA-256 checksum for integrity verification."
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

    if args.verify is not None:
        expected = args.verify.lower()

        if len(expected) != 64 or any(
            character not in "0123456789abcdef"
            for character in expected
        ):
            parser.error(
                "--verify requires a valid 64-character SHA-256 checksum."
            )

        if checksum == expected:
            print("Verification: MATCH")
        else:
            print("Verification: MISMATCH")
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
