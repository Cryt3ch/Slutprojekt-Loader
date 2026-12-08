
"""A simple build automation tool for C programs."""

import argparse
import subprocess
from pathlib import Path


def main():
    """Compile a C source file using the MSVC compiler."""

    project = Path(__file__).resolve().parent.parent

    parser = argparse.ArgumentParser(
        description="Compile a C program using Visual Studio."
    )

    parser.add_argument(
        "--source",
        default="src/hello.c",
        help="Path to the C source file."
    )

    parser.add_argument(
        "--output",
        default="examples/hello.exe",
        help="Path to the compiled executable."
    )

    args = parser.parse_args()

    source = project / args.source
    output = project / args.output

    if not source.is_file():
        parser.error(f"File not found: {source}")

    if not output.parent.is_dir():
        parser.error(
            f"Output directory not found: {output.parent}"
        )

    print("Starting compilation...")
    print(f"Source: {source}")
    print(f"Output: {output}")

    try:
        subprocess.run(
            [
                "cl",
                "/nologo",
                "/W4",
                f"/Fe:{output}",
                str(source),
            ],
            cwd=project,
            check=True,
        )

    except FileNotFoundError:
        parser.exit(
            1,
            "Error: C compiler 'cl' was not found.\n"
        )

    except subprocess.CalledProcessError as error:
        parser.exit(
            error.returncode,
            "Error: Compilation failed.\n"
        )

    print(f"Program created: {output}")


if __name__ == "__main__":
    main()
