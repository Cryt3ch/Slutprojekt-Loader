
"""Automated tests for SHA-256 verification."""

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src" / "file_info.py"


class TestFileVerification(unittest.TestCase):
    """Test SHA-256 integrity verification."""

    def run_verification(self, checksum):
        """Create a temporary test file and verify its checksum."""
        data = b"Cybersecurity verification test"

        with tempfile.TemporaryDirectory() as directory:
            test_file = Path(directory) / "sample.bin"
            test_file.write_bytes(data)

            return subprocess.run(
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

    def test_matching_checksum(self):
        """A correct checksum should return MATCH."""
        data = b"Cybersecurity verification test"
        expected = hashlib.sha256(data).hexdigest()

        result = self.run_verification(expected)

        self.assertEqual(result.returncode, 0)
        self.assertIn("Verification: MATCH", result.stdout)

    def test_mismatching_checksum(self):
        """An incorrect checksum should return MISMATCH."""
        result = self.run_verification("0" * 64)

        self.assertEqual(result.returncode, 1)
        self.assertIn("Verification: MISMATCH", result.stdout)

    def test_invalid_checksum(self):
        """An invalid checksum should be rejected."""
        result = self.run_verification("invalid-hash")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "requires a valid 64-character SHA-256 checksum",
            result.stderr,
        )


if __name__ == "__main__":
    unittest.main()
