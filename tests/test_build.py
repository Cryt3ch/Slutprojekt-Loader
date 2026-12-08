
"""Automatiserade tester för vårt C-byggverktyg."""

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
        self.assertIn("Filen finns inte", result.stderr)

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


if __name__ == "__main__":
    unittest.main()
