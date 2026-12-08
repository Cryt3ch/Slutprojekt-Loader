"""Ett enkelt byggverktyg för C-program."""

import argparse
import subprocess
from pathlib import Path


def main():
    project = Path(__file__).resolve().parent.parent

    parser = argparse.ArgumentParser(
        description="Kompilera ett C-testprogram med Visual Studio."
    )

    parser.add_argument(
        "--source",
        default="src/hello.c",
        help="Sökväg till C-källfilen."
    )

    args = parser.parse_args()

    source = project / args.source
    output = project / "examples" / "hello.exe"

    if not source.is_file():
        parser.error(f"Filen finns inte: {source}")

    print("Startar kompilering...")

    try:
        subprocess.run(
            ["cl", "/nologo", "/W4", f"/Fe:{output}", str(source)],
            cwd=project,
            check=True
        )
    except FileNotFoundError:
        parser.exit(1, "Fel: C-kompilatorn cl hittades inte.\n")
    except subprocess.CalledProcessError as error:
        parser.exit(error.returncode, "Fel: Kompileringen misslyckades.\n")

    print(f"Programmet skapades: {output}")


if __name__ == "__main__":
    main()