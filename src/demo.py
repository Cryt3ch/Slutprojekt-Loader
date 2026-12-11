
"""One-command demonstration of the Python and C workflow."""

import hashlib
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
EXAMPLES = ROOT / "examples"


def main():
    """Build the inspector and verify a harmless binary sample."""

    EXAMPLES.mkdir(parents=True, exist_ok=True)

    print("=== Slutprojekt Loader Demonstration ===", flush=True)

    print("\n[1/3] Building C inspector...", flush=True)

    build = subprocess.run(
        [
            PYTHON,
            str(ROOT / "src" / "build.py"),
            "--source",
            "src/demo_loader.c",
            "--output",
            "examples/demo_loader.exe",
        ],
        cwd=ROOT,
        check=False,
    )

    if build.returncode != 0:
        print("Build failed.")
        return build.returncode

        
    # Verify that the compiled program targets Windows x64.
    arch_check = subprocess.run(
        [
            "dumpbin",
            "/headers",
            str(EXAMPLES / "demo_loader.exe"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    if (
        arch_check.returncode != 0
        or "8664 machine (x64)" not in arch_check.stdout
    ):
        print(
            "ERROR: Expected an x64 executable. "
            "Use the x64 Developer Command Prompt."
        )
        return 1

    print("Architecture verified: Windows x64", flush=True)


    print("\n[2/3] Preparing binary test data...", flush=True)

    data = bytes([
        0x00, 0xFF, 0x10, 0x41,
        0x42, 0x0A, 0x00, 0x7F,
    ])

    sample = EXAMPLES / "demo_sample.bin"
    sample.write_bytes(data)

    checksum = hashlib.sha256(data).hexdigest()

    print(f"File: {sample.name}")
    print(f"Size: {len(data)} bytes")
    print(f"SHA-256: {checksum}")

    print("\n[3/3] Running verified C inspection...", flush=True)

    result = subprocess.run(
        [
            PYTHON,
            str(ROOT / "src" / "run_demo.py"),
            "--input",
            str(sample),
            "--sha256",
            checksum,
        ],
        cwd=ROOT,
        check=False,
    )

    if result.returncode != 0:
        print("\nDemonstration failed.")
        return result.returncode

    print("\n=== DEMONSTRATION PASSED ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
