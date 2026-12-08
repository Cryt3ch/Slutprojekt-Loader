
"""Automated tests for the C build automation tool."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "src" / "build.py"


class TestBuild(unittest.TestCase):

    def run_build(self, *args):
        return subprocess.run(
            [sys.executable, str(BUILD), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_help(self):
        result = self.run_build("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("--source", result.stdout)

    def test_missing_source(self):
        result = self.run_build(
            "--source", "src/finns_inte.c"
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("File not found", result.stderr)

    def test_compile(self):
        result = self.run_build(
            "--source", "src/hello.c"
        )
        self.assertEqual(
            result.returncode, 0,
            result.stdout + result.stderr
        )
        self.assertTrue(
            (ROOT / "examples" / "hello.exe").is_file()
        )

        
    def test_custom_output(self):
        """Verify that a custom executable filename works."""
        output = ROOT / "examples" / "hello_custom_test.exe"

        try:
            result = self.run_build(
                "--source",
                "src/hello.c",
                "--output",
                "examples/hello_custom_test.exe",
            )

            self.assertEqual(
                result.returncode,
                0,
                result.stdout + result.stderr,
            )
            self.assertTrue(output.is_file())

        finally:
            output.unlink(missing_ok=True)

if __name__ == "__main__":
    unittest.main()
