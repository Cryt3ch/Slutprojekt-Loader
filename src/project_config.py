"""Manage metadata for the educational binary inspection project."""

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "project.json"


def main():
    parser = argparse.ArgumentParser(
        description="Manage project metadata."
    )

    parser.add_argument("--show", action="store_true")
    parser.add_argument("--version")
    parser.add_argument("--description")
    parser.add_argument("--payload", help="Set payload filename (e.g. calc.bin).")

    args = parser.parse_args()

    try:
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Configuration error: {error}\n")

    if args.version is not None:
        if not re.fullmatch(r"\d+\.\d+\.\d+", args.version):
            parser.error("Version must use the format X.Y.Z.")

    if (
        args.version is not None
        or args.description is not None
        or args.payload is not None
    ):
        backup = CONFIG.with_suffix(".json.bak")

        try:
            backup.write_bytes(CONFIG.read_bytes())

            if args.version is not None:
                config["version"] = args.version

            if args.description is not None:
                config["description"] = args.description

            if args.payload is not None:
                config["payload"] = args.payload

            CONFIG.write_text(
                json.dumps(config, indent=4) + "\n",
                encoding="utf-8",
            )

        except OSError as error:
            parser.exit(1, f"Write error: {error}\n")

        print("Project metadata updated.")
        print(f"Backup: {backup.name}")

    if args.show:
        print(json.dumps(config, indent=4))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())