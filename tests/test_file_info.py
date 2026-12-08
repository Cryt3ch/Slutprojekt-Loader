
"""Automated tests for the binary file analyzer."""

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src" / "file_info.py"


class TestFileInfo(unittest.TestCase):

    def run_analyzer(self, *args):
        """Execute the analyzer and capture its output."""
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_help(self):
        """Verify that the help command works."""
        result = self.run_analyzer("--help")

        self.assertEqual(result.returncode, 0)
        self.assertIn("--input", result.stdout)

    def test_missing_file(self):
        """Verify that missing files are handled."""
        result = self.run_analyzer(
            "--input", "nonexistent_test_file.bin"
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("File not found", result.stderr)

    def test_sha256(self):
        """Verify the checksum using known test data."""
        data = b"Cybersecurity Final Project"
        expected_hash = hashlib.sha256(data).hexdigest()

        with tempfile.TemporaryDirectory() as directory:
            test_file = Path(directory) / "sample.bin"
            test_file.write_bytes(data)

            result = self.run_analyzer(
                "--input", str(test_file)
            )

        self.assertEqual(result.returncode, 0)
        self.assertIn("File: sample.bin", result.stdout)
        self.assertIn(f"Size: {len(data)} bytes", result.stdout)
        self.assertIn(expected_hash, result.stdout)


if __name__ == "__main__":
    unittest.main()
    
## Binary File Inspection

The project includes a Python utility for inspecting binary
files and calculating SHA-256 checksums.

### Usage

```cmd
.venv\Scripts\python.exe src\file_info.py --input examples\hello.exe
```

### Example Output

```text
File: hello.exe
Size: 140288 bytes
SHA-256: a9fd4383f724d36c90cb1bfe27c546f2b41f4f6c6fe38aa17a0585b56756bc31
```

The utility reads the file without executing it.

### Automated Tests

Run all tests:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The test suite verifies:

- C compilation
- Command-line help
- Missing source file handling
- Missing input file handling
- SHA-256 checksum accuracy

Current result: 6 tests passing.
