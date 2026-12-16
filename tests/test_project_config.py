
"""Automated tests for project metadata management."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class TestProjectConfig(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name)
        (self.root / "src").mkdir()
        (self.root / "config").mkdir()

        self.script = self.root / "src" / "project_config.py"
        self.config = self.root / "config" / "project.json"

        shutil.copy2(
            ROOT / "src" / "project_config.py",
            self.script,
        )

        self.original = {
            "project_name": "Test Project",
            "version": "1.0.0",
            "description": "Original description",
        }

        self.config.write_text(
            json.dumps(self.original),
            encoding="utf-8",
        )

    def run_config(self, *args):
        return subprocess.run(
            [sys.executable, str(self.script), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def read_config(self):
        return json.loads(
            self.config.read_text(encoding="utf-8")
        )

    def test_show(self):
        result = self.run_config("--show")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(
            json.loads(result.stdout),
            self.original,
        )

    def test_update_version(self):
        result = self.run_config("--version", "1.2.0")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(
            self.read_config()["version"], "1.2.0"
        )

    def test_update_description(self):
        result = self.run_config(
            "--description", "Updated description"
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(
            self.read_config()["description"],
            "Updated description",
        )

    def test_invalid_version(self):
        result = self.run_config("--version", "invalid")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.read_config(), self.original)

    def test_backup(self):
        result = self.run_config("--version", "2.0.0")
        self.assertEqual(result.returncode, 0)

        backup = self.config.with_suffix(".json.bak")
        self.assertTrue(backup.is_file())

        self.assertEqual(
            json.loads(backup.read_text(encoding="utf-8")),
            self.original,
        )

    def test_missing_config(self):
        self.config.unlink()
        result = self.run_config("--show")
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
