"""Run the configured payload through the compiled loader."""

import argparse
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "project.json"
LOADER = ROOT / "examples" / "demo_loader.exe"


def main():
    parser = argparse.ArgumentParser(
        description="Build the loader and run the configured payload."
    )
    parser.add_argument(
        "--payload-dir",
        default=r"C:\Lab",
        help="Directory containing the payload file.",
    )
    parser.add_argument(
        "--skip-build",
        action="store_true",
        help="Skip building the loader.",
    )
    args = parser.parse_args()

    if not CONFIG.is_file():
        print(f"Error: Config not found: {CONFIG}", file=sys.stderr)
        return 1

    try:
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"Error: Cannot read config: {error}", file=sys.stderr)
        return 1

    payload_name = config.get("payload")
    if not payload_name:
        print("Error: No payload configured.", file=sys.stderr)
        return 1

    payload_path = Path(args.payload_dir) / payload_name
    if not payload_path.is_file():
        print(f"Error: Payload not found: {payload_path}", file=sys.stderr)
        return 1

    if not args.skip_build:
        print("Building loader...", flush=True)
        build = subprocess.run(
            [
                sys.executable,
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
            print("Build failed.", file=sys.stderr)
            return build.returncode

    if not LOADER.is_file():
        print(f"Error: Loader not found: {LOADER}", file=sys.stderr)
        return 1

    print(f"Running loader with payload: {payload_path}", flush=True)
    result = subprocess.run([str(LOADER), str(payload_path)], check=False)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())