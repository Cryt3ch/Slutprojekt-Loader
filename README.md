\# Python \& C Build Automation



\## Overview



This project is developed as part of the Programming for Penetration Testers course.



It currently provides a Python command-line tool that automates the compilation of a simple C program using Microsoft Visual C++ (MSVC).



\*\*Status:\*\* Initial prototype. The final project functionality is still under development.



\## Technologies



\- Python 3.13

\- C (x64)

\- Visual Studio Enterprise 2026

\- argparse, subprocess, pathlib

\- unittest



\## Project Structure



\- `src/build.py` — Python build automation tool

\- `src/hello.c` — Sample C application

\- `tests/test\_build.py` — Automated tests

\- `examples/` — Generated example executables



\## Requirements



\- Windows 11

\- Python 3.13

\- Visual Studio with C++ build tools



\## Usage



Open an x64 Developer Command Prompt for Visual Studio.



Compile the sample application:



&#x20;   .venv\\Scripts\\python.exe src\\build.py --source src\\hello.c



Display help:



&#x20;   .venv\\Scripts\\python.exe src\\build.py --help



Run automated tests:



&#x20;   .venv\\Scripts\\python.exe -m unittest discover -s tests -v



\## Test Results



All three automated tests passed:



\- Successful C compilation

\- Command-line help

\- Missing source-file handling



\## Next Steps



\- Improve error handling

\- Add more automated tests

\- Expand Python automation functionality

\- Document the completed course project



\## Disclaimer



This project is intended for educational use in authorized development and cybersecurity laboratory environments.







\## Binary File Inspection



This project includes a Python utility for inspecting binary

files and calculating SHA-256 checksums.



The tool reads files without executing them.



\### Usage



Run the binary file analyzer:



&#x20;   .venv\\Scripts\\python.exe src\\file\_info.py --input examples\\hello.exe



\### Features



\- Read binary files

\- Display file size

\- Calculate SHA-256 checksums

\- Validate command-line arguments

\- Handle missing files and read errors



\### Automated Testing



Run all tests:



&#x20;   .venv\\Scripts\\python.exe -m unittest discover -s tests -v



The project currently contains six automated tests.



All six tests passed during local development.





## SHA-256 Integrity Verification



The binary file analyzer supports SHA-256 integrity verification.



Use the `--verify` argument to compare a file's calculated

SHA-256 checksum against an expected checksum.



\### Usage



&#x20;   .venv\\Scripts\\python.exe src\\file\_info.py --input examples\\hello.exe --verify EXPECTED\_SHA256



Replace `EXPECTED\_SHA256` with the actual 64-character checksum.



\### Verification Results



\- MATCH: The calculated checksum matches the expected checksum.

\- MISMATCH: The checksums differ. The program returns exit code 1.

\- Invalid checksum: The program rejects an incorrectly formatted SHA-256 value.



\### Automated Testing



Run the complete test suite:



&#x20;   .venv\\Scripts\\python.exe -m unittest discover -s tests -v



The project currently contains nine automated tests.



All nine tests passed during local development.





