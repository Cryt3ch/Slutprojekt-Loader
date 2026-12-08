
"""A simple build automation tool for C programs."""

import argparse
import subprocess
from pathlib import Path


def main():
    """Compile a C source file using the MSVC compiler."""

    project = Path(__file__).resolve().parent.parent

    parser = argparse.ArgumentParser(
        description="Compile a C test program using Visual Studio."
    )

    parser.add_argument(
        "--source",
        default="src/hello.c",
        help="Path to the C source file."
    )

    args = parser.parse_args()

    source = project / args.source
    output = project / "examples" / "hello.exe"

    if not source.is_file():
        parser.error(f"File not found: {source}")

    print("Starting compilation...")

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
