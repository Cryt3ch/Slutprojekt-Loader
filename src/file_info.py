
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

"""Automated tests for SHA-256 file verification."""

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src" / "file_info.py"


class TestFileVerification(unittest.TestCase):
    """Test matching, mismatching, and invalid checksums."""

    def run_verification(self, checksum):
        """Create a temporary file and verify its checksum."""
        data = b"Cybersecurity verification test"

        with tempfile.TemporaryDirectory() as directory:
            test_file = Path(directory) / "sample.bin"
            test_file.write_bytes(data)

            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--input",
                    str(test_file),
                    "--verify",
                    checksum,
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )

        return result

    def test_matching_checksum(self):
        """Verify that a correct checksum returns MATCH."""
        data = b"Cybersecurity verification test"
        expected = hashlib.sha256(data).hexdigest()

        result = self.run_verification(expected)

        self.assertEqual(result.returncode, 0)
        self.assertIn("Verification: MATCH", result.stdout)

    def test_mismatching_checksum(self):
        """Verify that an incorrect checksum returns MISMATCH."""
        result = self.run_verification("0" * 64)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Verification: MISMATCH", result.stdout)

    def test_invalid_checksum(self):
        """Verify that an invalid checksum is rejected."""
        result = self.run_verification("invalid-hash")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "requires a valid 64-character SHA-256 checksum",
            result.stderr,
        )


if __name__ == "__main__":
    unittest.main()
