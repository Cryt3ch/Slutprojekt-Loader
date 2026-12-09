
"""Automated tests for the C demonstration loader."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUILD_SCRIPT = ROOT / "src" / "build.py"
LOADER = ROOT / "examples" / "demo_loader.exe"


class TestDemoLoader(unittest.TestCase):
    """Test safe binary file loading and error handling."""

    @classmethod
    def setUpClass(cls):
        """Compile the C demonstration loader."""
        result = subprocess.run(
            [
                sys.executable,
                str(BUILD_SCRIPT),
                "--source",
                "src/demo_loader.c",
                "--output",
                "examples/demo_loader.exe",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        if result.returncode != 0:
            raise RuntimeError(
                result.stdout + result.stderr
            )

    def test_load_binary_file(self):
        """Verify that binary data is loaded correctly."""
        with tempfile.TemporaryDirectory() as directory:
            sample = Path(directory) / "sample.bin"
            sample.write_bytes(b"TESTDATA")

            result = subprocess.run(
                [str(LOADER), str(sample)],
                capture_output=True,
                text=True,
                check=False,
            )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Loaded bytes: 8", result.stdout)
        self.assertIn(
            "54 45 53 54 44 41 54 41",
            result.stdout,
        )

    def test_missing_file(self):
        """Verify that missing files are rejected."""
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "missing.bin"

            result = subprocess.run(
                [str(LOADER), str(missing)],
                capture_output=True,
                text=True,
                check=False,
            )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "Cannot open input file",
            result.stderr,
        )

    def test_empty_file(self):
        """Verify that empty files are rejected."""
        with tempfile.TemporaryDirectory() as directory:
            sample = Path(directory) / "empty.bin"
            sample.write_bytes(b"")

            result = subprocess.run(
                [str(LOADER), str(sample)],
                capture_output=True,
                text=True,
                check=False,
            )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "Invalid or oversized file",
            result.stderr,
        )

        
    def test_binary_stdin(self):
        """Verify that binary stdin preserves special byte values."""
        data = bytes([
            0x00, 0xFF, 0x10, 0x41,
            0x42, 0x0A, 0x00, 0x7F,
        ])

        result = subprocess.run(
            [str(LOADER), "-"],
            input=data,
            capture_output=True,
            check=False,
        )

        self.assertEqual(
            result.returncode,
            0,
            result.stdout.decode(errors="replace")
            + result.stderr.decode(errors="replace"),
        )

        self.assertIn(b"Loaded bytes: 8", result.stdout)
        self.assertIn(
            b"00 FF 10 41 42 0A 00 7F",
            result.stdout,
        )

if __name__ == "__main__":
    unittest.main()
    
    def test_binary_stdin(self):
        """Verify that binary stdin preserves special byte values."""
        data = bytes([
            0x00, 0xFF, 0x10, 0x41,
            0x42, 0x0A, 0x00, 0x7F,
        ])

        result = subprocess.run(
            [str(LOADER), "-"],
            input=data,
            capture_output=True,
            check=False,
        )

        self.assertEqual(
            result.returncode,
            0,
            result.stdout.decode(errors="replace")
            + result.stderr.decode(errors="replace"),
        )

        self.assertIn(b"Loaded bytes: 8", result.stdout)

        self.assertIn(
            b"00 FF 10 41 42 0A 00 7F",
            result.stdout,
        )
