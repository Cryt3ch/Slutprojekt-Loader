
"""Coordinate SHA-256 verification and safe C file inspection."""

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "src" / "file_info.py"
LOADER = ROOT / "examples" / "demo_loader.exe"


def main():
    """Verify a file before inspecting it with the C demo loader."""
    parser = argparse.ArgumentParser(
        description="Verify and inspect a file without executing its contents."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input file."
    )

    parser.add_argument(
        "--sha256",
        required=True,
        help="Expected SHA-256 checksum."
    )

    args = parser.parse_args()
    input_file = Path(args.input).resolve()

    if not input_file.is_file():
        parser.error(f"File not found: {input_file}")

    if not LOADER.is_file():
        parser.error(
            "Demo loader not found. Compile src/demo_loader.c first."
        )

    print("Step 1: Verifying file integrity...", flush=True)

    verification = subprocess.run(
        [
            sys.executable,
            str(VERIFIER),
            "--input",
            str(input_file),
            "--verify",
            args.sha256,
        ],
        check=False,
    )

    if verification.returncode != 0:
        print(
            "Error: Integrity verification failed. Inspection cancelled.",
            file=sys.stderr,
        )
        return 1

    print("\nStep 2: Inspecting binary data...", flush=True)

    try:
        inspection = subprocess.run(
            [str(LOADER), str(input_file)],
            check=False,
        )
    except OSError as error:
        print(f"Error: Cannot start demo loader: {error}", file=sys.stderr)
        return 1

    return inspection.returncode


if __name__ == "__main__":
    raise SystemExit(main())
