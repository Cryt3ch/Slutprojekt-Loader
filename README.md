# Python & C Build Automation and Integrity Verification

## Overview

This educational project was developed for the **Programming for Penetration Testers** course. It combines Python automation with a C-based binary inspection demonstration. The workflow compiles C programs, calculates and checks SHA-256 digests, and reads approved test files into memory **without executing their contents**.

**Status:** Working educational prototype. The latest local test run completed **18 tests successfully**. The final deliverable has not yet been confirmed against every course assessment requirement.

## Features

- Compile C source files with Microsoft Visual C++ (MSVC) using Python.
- Choose input source and output executable paths through command-line arguments.
- Display a file's name, size, and SHA-256 digest.
- Compare a file's SHA-256 digest with an expected value.
- Inspect up to 1 MiB of binary input in a C demonstration program, showing its first eight bytes in hexadecimal.
- Stop the integrated demonstration if file verification fails.
- Run automated unit and integration tests using Python's standard library.

## Requirements

- Windows 11, x64
- Python 3.13
- Visual Studio 2026 with **Desktop development with C++** (MSVC compiler)
- An **x64 Developer Command Prompt** for Visual Studio
- Git (for version control)

No third-party Python packages are needed for the current implementation.

## Project Structure

```text
Slutprojekt-Loader/
├── src/
│   ├── build.py
│   ├── demo_loader.c
│   ├── file_info.py
│   ├── hello.c
│   └── run_demo.py
├── tests/
│   ├── test_build.py
│   ├── test_demo_loader.py
│   ├── test_file_info.py
│   ├── test_file_verification.py
│   └── test_run_demo.py
├── examples/              # Generated executables (not tracked by Git)
├── .gitignore
└── README.md
```

## Set Up the Development Environment

Open the **x64 Developer Command Prompt** for Visual Studio, then navigate to the project:

```cmd
cd /d C:\Cybersecurity\Slutprojekt-Loader
```

On the development machine, Python 3.13 is installed under the current Windows user's profile. If the virtual environment has not been created, run:

```cmd
"%LOCALAPPDATA%\Programs\Python\Python313\python.exe" -m venv .venv
```

Check Python and the MSVC compiler:

```cmd
.venv\Scripts\python.exe --version
cl
```

The compiler should report **for x64**. If it reports x86, initialize the x64 environment:

```cmd
call "C:\Program Files\Microsoft Visual Studio\18\Enterprise\Common7\Tools\VsDevCmd.bat" -arch=amd64 -host_arch=amd64
```

The Visual Studio path above is specific to the development machine; other installations may use a different path.

## Build and Run the C Sample

Compile the harmless example program:

```cmd
.venv\Scripts\python.exe src\build.py --source src\hello.c --output examples\hello.exe
```

Run the result:

```cmd
examples\hello.exe
```

Expected message:

```text
Python & C Build Automation - x64 test successful!
```

To choose another output filename:

```cmd
.venv\Scripts\python.exe src\build.py --source src\hello.c --output examples\hello_custom.exe
```

## Inspect a File and Calculate SHA-256

```cmd
.venv\Scripts\python.exe src\file_info.py --input examples\hello.exe
```

The program displays the file name, size in bytes, and SHA-256 checksum. File sizes and digests can change after recompilation.

To compare the file with a previously recorded SHA-256 checksum:

```cmd
.venv\Scripts\python.exe src\file_info.py --input examples\hello.exe --verify EXPECTED_SHA256
```

Replace `EXPECTED_SHA256` with the actual 64-character hexadecimal checksum. The tool reports `Verification: MATCH` or `Verification: MISMATCH`; invalid checksums are rejected.

## Build and Run the C Demonstration Loader

Compile the C program:

```cmd
.venv\Scripts\python.exe src\build.py --source src\demo_loader.c --output examples\demo_loader.exe
```

Inspect an existing sample file:

```cmd
examples\demo_loader.exe examples\hello.exe
```

Example output (file size and bytes may vary):

```text
Demo Loader - File Inspection
Loaded bytes: 140288
First bytes: 4D 5A 90 00 03 00 00 00
Status: File loaded into memory successfully.
```

The C program allocates memory, reads file bytes, prints an eight-byte preview, and releases its allocated memory. It does **not** execute the input file.

## Run the Integrated Python and C Workflow

First compile `demo_loader.exe` using the previous section. Calculate the SHA-256 digest of the intended input file:

```cmd
.venv\Scripts\python.exe src\file_info.py --input examples\hello.exe
```

Then use the reported digest in the integrated command:

```cmd
.venv\Scripts\python.exe src\run_demo.py --input examples\hello.exe --sha256 EXPECTED_SHA256
```

The workflow verifies the file before starting the C inspection program. If verification fails, the workflow stops without launching the inspector.

## Automated Tests

Run the complete test suite from the project directory in an x64 Developer Command Prompt:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The suite covers MSVC compilation, configurable build output, command-line help, missing input files, empty files, binary reads, SHA-256 digest calculation and validation, and integrated verification behavior.

**Latest verified local result:**

```text
Ran 18 tests

OK
```

Some tests compile C programs and therefore require the MSVC environment.

## Security and Limitations

- This is an **educational demonstration**, not a production security product.
- The C inspection program **never executes arbitrary file contents or shellcode**.
- SHA-256 establishes a match with an expected digest; it does not prove that the file is safe. Trust depends on where the expected digest came from.
- The C inspector rejects empty files and files larger than **1 MiB**.
- The integrated workflow reads the input file into memory, verifies its SHA-256 checksum, and transfers the same verified bytes to the C inspector through binary stdin. This avoids reopening the original input file after verification and addresses the previously identified time-of-check to time-of-use (TOCTOU) issue in this workflow.

- The implementation currently targets **Windows x64** and requires MSVC.
- Generated `.exe` files are excluded from Git. Rebuild them locally with `build.py`.

## Project Status and Next Steps


This repository contains a working Python-and-C cybersecurity prototype with 18 passing automated tests. The project includes binary file inspection, SHA-256 integrity verification, and verified data transfer through stdin. Remaining work includes reviewing the exact course assessment requirements, expanding security tests, and preparing the GitHub repository for submission.


## Disclaimer

Use this project only in authorized development and cybersecurity laboratory environments. It is designed for safe file inspection and verification, not payload execution or security-control evasion.


## One-Command Demonstration

Run this command from the project directory in the
x64 Developer Command Prompt for Visual Studio:

```cmd
.venv\Scripts\python.exe src\demo.py
```

The demonstration automatically:

1. Compiles the C binary inspector.
2. Creates a harmless binary test sample.
3. Calculates its SHA-256 checksum.
4. Verifies the checksum and passes the verified bytes
   to the C inspector.

Expected final output:

```text
=== DEMONSTRATION PASSED ===
```

This demonstration validates binary inspection and
integrity verification. It does not execute shellcode.



## Restricted Windows Calculator Demonstration

This separate C demonstration launches Windows Calculator only
when the input file contains the exact marker `CALC-DEMO-V1`.

It does not execute binary file contents or shellcode.

### Create the test file

Run from the repository root:

```cmd
py -3.13 -c "from pathlib import Path; p=Path('examples'); p.mkdir(exist_ok=True); (p/'calc_demo.bin').write_bytes(b'CALC-DEMO-V1')"
```

### Compile for Windows x64

Use the x64 Developer Command Prompt:

```cmd
py -3.13 src\build.py --source src\calc_demo.c --output examples\calc_demo.exe
```

### Run the demonstration

```cmd
examples\calc_demo.exe examples\calc_demo.bin
```

Expected result:

```text
Demo file accepted.
Windows Calculator started successfully.
```

### Limitations

This demonstration uses CreateProcessW to launch Calculator
after checking a fixed input marker.

It does not execute an msfvenom-generated raw payload.
That course requirement remains outstanding.


