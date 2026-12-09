
"""Verify binary data before passing it to the C inspection program."""

import argparse
import hashlib
import hmac
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOADER = ROOT / "examples" / "demo_loader.exe"
MAX_FILE_SIZE = 1024 * 1024


def main():
    """Verify file integrity and inspect the same bytes with C."""
    parser = argparse.ArgumentParser(
        description="Verify and inspect binary data without executing it."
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

    if re.fullmatch(r"[0-9a-fA-F]{64}", args.sha256) is None:
        parser.error(
            "--sha256 requires a valid 64-character SHA-256 checksum."
        )

    try:
        with input_file.open("rb") as source:
            data = source.read(MAX_FILE_SIZE + 1)
    except OSError as error:
        print(f"Error: Cannot read input file: {error}", file=sys.stderr)
        return 1

    if not data or len(data) > MAX_FILE_SIZE:
        print(
            "Error: Input file is empty or exceeds the size limit.",
            file=sys.stderr,
        )
        return 1

    checksum = hashlib.sha256(data).hexdigest()

    print("Step 1: Verifying file integrity...", flush=True)
    print(f"File: {input_file.name}")
    print(f"Size: {len(data)} bytes")
    print(f"SHA-256: {checksum}")

    if not hmac.compare_digest(checksum, args.sha256.lower()):
        print("Verification: MISMATCH")
        print(
            "Error: Integrity verification failed. Inspection cancelled.",
            file=sys.stderr,
        )
        return 1

    print("Verification: MATCH", flush=True)
    print("\nStep 2: Inspecting binary data...", flush=True)

    try:
        inspection = subprocess.run(
            [str(LOADER), "-"],
            input=data,
            check=False,
        )
    except OSError as error:
        print(
            f"Error: Cannot start demo loader: {error}",
            file=sys.stderr,
        )
        return 1

    return inspection.returncode


if __name__ == "__main__":
    raise SystemExit(main())
