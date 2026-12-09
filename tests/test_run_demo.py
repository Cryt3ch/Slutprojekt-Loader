
"""Integration tests for the Python and C demonstration workflow."""

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUILD_SCRIPT = ROOT / "src" / "build.py"
RUN_DEMO = ROOT / "src" / "run_demo.py"


class TestRunDemo(unittest.TestCase):
    """Test file verification and safe C inspection integration."""

    @classmethod
    def setUpClass(cls):
        """Compile the C demonstration program."""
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
            raise RuntimeError(result.stdout + result.stderr)

    def run_workflow(self, file_path, checksum):
        """Execute the complete verification and inspection workflow."""
        return subprocess.run(
            [
                sys.executable,
                str(RUN_DEMO),
                "--input",
                str(file_path),
                "--sha256",
                checksum,
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_valid_file(self):
        """A verified file should be inspected successfully."""
        data = b"SAFE_DEMO_DATA"
        checksum = hashlib.sha256(data).hexdigest()

        with tempfile.TemporaryDirectory() as directory:
            sample = Path(directory) / "sample.bin"
            sample.write_bytes(data)

            result = self.run_workflow(sample, checksum)

        self.assertEqual(
            result.returncode,
            0,
            result.stdout + result.stderr,
        )
        self.assertIn("Verification: MATCH", result.stdout)
        self.assertIn(
            "Step 2: Inspecting binary data",
            result.stdout,
        )
        self.assertIn(
            f"Loaded bytes: {len(data)}",
            result.stdout,
        )

    def test_invalid_checksum(self):
        """A checksum mismatch should prevent inspection."""
        with tempfile.TemporaryDirectory() as directory:
            sample = Path(directory) / "sample.bin"
            sample.write_bytes(b"SAFE_DEMO_DATA")

            result = self.run_workflow(sample, "0" * 64)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Verification: MISMATCH", result.stdout)
        self.assertNotIn(
            "Step 2: Inspecting binary data",
            result.stdout,
        )

    def test_missing_file(self):
        """A missing file should be rejected."""
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "missing.bin"

            result = self.run_workflow(missing, "0" * 64)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("File not found", result.stderr)


if __name__ == "__main__":
    unittest.main()
