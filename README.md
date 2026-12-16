# Slutprojekt-Loader


## Python Project Configuration

The project includes a Python-based metadata management
utility in `src/project_config.py`.

### Features

- Read and update JSON project metadata.
- Modify project version and description.
- Validate version numbers.
- Automatically create configuration backups.
- Handle missing configuration files.

### Automated verification

Verified on 16 December 2026:

- Configuration backup: PASSED
- Invalid version handling: PASSED
- Missing configuration handling: PASSED
- Display configuration: PASSED
- Update description: PASSED
- Update version: PASSED

Test result: 6/6 passed in 0.356 seconds.

The configuration utility modifies project metadata only.
It does not modify executable code or implement shellcode
execution.


**Python & C Build Automation, Binary Inspection and Integrity Verification**

> **Scope:** This README describes the **published, inspection-only baseline** of the repository. It does not describe or validate separate local execution experiments. Do not use the demonstration or automated tests with a modified `demo_loader.c` that executes input bytes.

## Overview

This educational project was developed for the *Programming for Penetration Testers* course. It uses Python to automate Microsoft Visual C++ builds and SHA-256 integrity checks, together with a C program that reads and inspects binary input without running it.

**Verified 11 December 2026 (public inspection-only baseline):** the one-command demonstration passed, Windows x64 architecture was confirmed, and **all 18 automated tests passed** in 11.309 seconds (`OK`). These results do **not** validate the separate local execution experiment.

## Features

- Build configurable C source files using Python and MSVC.
- Inspect file sizes and calculate SHA-256 digests.
- Compare calculated SHA-256 digests with supplied expected values.
- Read up to **1 MiB** of binary input, from a file or binary standard input.
- Print the number of bytes and the first eight bytes in hexadecimal.
- Verify bytes before forwarding them to the C inspector.
- Run a separate, fixed-marker Calculator demonstration that starts the Windows application through the documented Windows process API; it **does not execute shellcode**.

## Requirements

- Windows 11 x64
- Python 3.13
- Visual Studio with the **Desktop development with C++** workload (MSVC)
- An **x64 Developer Command Prompt**
- Git, if cloning the repository

The Python implementation uses the standard library only.

## Project layout

```text
Slutprojekt-Loader/
├── src/
│   ├── build.py          # Compile C with MSVC
│   ├── demo_loader.c     # Inspect binary input; no execution in public baseline
│   ├── file_info.py      # Show size / SHA-256 and optionally verify
│   ├── run_demo.py       # Verify and forward identical binary bytes for inspection
│   ├── demo.py           # One-command inspection demonstration
│   ├── calc_demo.c       # Separate marker-checked Calculator demonstration
│   └── hello.c          # Harmless build example
├── tests/                # Python unit and integration tests
├── examples/             # Local generated outputs
└── README.md
```

## Quick start — published inspection-only baseline

Open an **x64 Developer Command Prompt** on the development computer. These instructions must be used only with the non-executing version of `src/demo_loader.c` from the published baseline; a local experiment that executes raw input is **not compatible** with this demonstration or its test data.

```cmd
cd /d C:\Cybersecurity\Slutprojekt-Loader
cl
```

The compiler should report `for x64`. If it reports x86, open the correct x64 prompt before proceeding.

To compile and run the harmless example:

```cmd
py -3.13 src\build.py --source src\hello.c --output examples\hello.exe
examples\hello.exe
```

To inspect its size and SHA-256 digest:

```cmd
py -3.13 src\file_info.py --input examples\hello.exe
```

To run the **inspection-only** end-to-end demonstration:

```cmd
py -3.13 src\demo.py
```

The expected success marker is:

```text
=== DEMONSTRATION PASSED ===
```

`demo.py` builds the C inspector, creates eight harmless test bytes, verifies their SHA-256 digest and passes those bytes to the inspector. It is intentionally **not suitable for an executing loader**.

## Individual inspection commands

For the published inspection-only source:

```cmd
py -3.13 src\build.py --source src\demo_loader.c --output examples\demo_loader.exe
examples\demo_loader.exe examples\hello.exe
```

Typical output (byte count and preview vary by file):

```text
Demo Loader - File Inspection
Loaded bytes: <number>
First bytes: <eight hexadecimal bytes>
Status: File loaded into memory successfully.
```

The public version reads the input into allocated memory, displays the preview, and frees that memory. It does **not** treat input bytes as executable instructions.

## Automated tests

For the **published non-executing version only**:

```cmd
py -3.13 -m unittest discover -s tests -v
```

Verified test result from 11 December 2026, using the public inspection-only version:

```text
Ran 18 tests in 11.309s

OK
```

Tests must be reviewed and isolated before use with any materially modified implementation; these results cannot be transferred to the separate local experimental source version.

## Separate Windows Calculator example

The repository also includes `src/calc_demo.c`. It accepts a file containing the fixed marker `CALC-DEMO-V1`, then starts Calculator through `CreateProcessW`. This is a safe functional example of ordinary process creation and **is not equivalent to executing an `msfvenom` raw payload**.

## Test environment and version boundaries

Development and compilation take place on a physical Windows 11 computer. A separate Windows 11 VMware virtual machine has been used for laboratory observations. The VM does not require the Python development environment to run a previously compiled executable.

The owner has also kept separate **local, experimental** changes after the public baseline. Those changes are not represented by this README, its test commands or the previously passing test suite. Experimental execution results must be documented and assessed separately, without implying they were reproduced by the public inspector.

## Security limitations

- This is an educational prototype, not a production security product.
- A matching SHA-256 checksum demonstrates equality to an expected digest, **not** that the bytes are safe or trusted.
- The C inspector rejects empty files and files greater than 1 MiB.
- All demonstrations must be run only on authorized systems and with understood test inputs.
- The public project's baseline does not provide generic shellcode execution or security-control evasion.

## Current status

**Published repository:** inspection, build automation, integrity checks, and a separate marker-based Calculator demonstration are implemented. The inspection-only demonstration and all 18 automated tests were verified successfully on 11 December 2026.

**Local research:** additional experiments have been developed locally, but the latest version's complete build and execution behavior have not been independently reverified. These experiments should remain separately documented, and must not be conflated with the published, inspection-only project.

**Submission note:** The public inspection-only baseline and marker-based Calculator example do **not** by themselves satisfy a requirement specifically asking for execution of a raw `msfvenom` payload. Assessment against that requirement requires separate, authorized evidence and a clear agreement about the permitted submission method.

## Course Requirement: Payload Execution (Manual Verification Status)

The automated Python tests verify **binary inspection and integrity checks**, including file size, SHA-256, stdin handling, and error cases. They **do not** test execution of raw shellcode. The instructor separately requested an authorized Windows x64 laboratory demonstration using a raw `msfvenom`-generated payload that launches `calc.exe`.

**Recorded laboratory observations (11 December 2026):**

1. The raw `calc.bin` payload was generated in Kali using `msfvenom -p windows/x64/exec CMD=calc.exe -f raw -o calc.bin`. Its recorded size was **276 bytes** and SHA-256 was `68f32dc0a7fc06a2b8f3af7784bd410f6d10ac8346ca8a50df7d2515b0fd89d8`.
2. The same SHA-256 digest was independently observed for `C:\Lab\calc.bin` in the isolated Windows 11 x64 VM. The experimental loader's output showed **276 bytes loaded**, with the first eight bytes `FC 48 83 E4 F0 E8 C0 00`.
3. A separate **local experimental** version of `demo_loader.c` included an execution attempt and an SEH `__try` / `__finally` block. Its terminal output included `Attempting to execute payload...` and `Execution finished or interrupted. Cleaning up memory...`. The latter message confirms that the cleanup block was reached in that observation; it does not, by itself, prove that all resource cleanup succeeded or that the payload completed successfully.
4. The developer reported that **Windows Calculator opened during one laboratory attempt**. Subsequent attempts did **not** consistently reproduce that outcome. Windows Application and Error Reporting logs recorded two `demo_loader.exe` crashes at **20:10:19** and **20:11:29** on 11 December 2026, both with `0xC0000005` (access violation).

**Verification conclusion:** The payload's integrity and the loader's file-reading behavior were verified. A Calculator launch was observed by the developer during one attempt, but **repeatable successful execution of the latest experimental build has not been established**. The crash reports and observed output remain part of the manual laboratory evidence.

**Version boundary:** The public repository's `main` branch contains an **inspection-only baseline** and a separate marker-based Calculator example. It does **not** contain the local experimental shellcode-execution changes. Any assessment of the instructor's execution requirement must use separately identified, authorized laboratory evidence and an agreed submission method; the 18 passing public tests must not be presented as validation of that requirement.

## Manual Verification in Lab: Paint and Additional File Checks

The following observations were recorded for the **separate local experimental loader** in an authorized Windows 11 x64 VMware laboratory. They are **not** results from the public inspection-only build.

**Observed test results:**

- **`calc.bin`:** The loader previously read 276 bytes. Its SHA-256 digest matched between Kali and the Windows VM. Calculator was reported to have opened in one earlier laboratory attempt, but subsequent behavior was inconsistent.
- **`paint.bin`:** The payload file was 279 bytes. SHA-256 matched between Kali and the physical Windows host: `b14124f1f1da9dd58c3bfd454e3d97ff72f313840056dc13f64bd263e76be3f0`. In the Windows VM, the experimental loader reported `Loaded bytes: 279` and `First bytes: FC 48 83 E4 F0 E8 C0 00`. These messages verify the reported file-reading behavior, not the result of the attempted execution.
- The experimental loader displayed `Attempting to execute payload...` followed by `Execution finished or interrupted. Cleaning up memory...`. The second message indicates that the SEH `__finally` block was entered; it **does not establish** successful shellcode completion, normal process exit, or full resource cleanup.
- A download request for **`msgbox.bin`** returned **HTTP 404**. The subsequent attempt to open it reported `Error: Cannot open input file.` No `msgbox.bin` payload result was obtained.
- Windows Event Logs separately documented two earlier `demo_loader.exe` crashes with `0xC0000005` (access violation).

**Limits of the observations:** The available console logs do not establish that Paint opened or that the latest experimental build reliably launched Calculator. No evidence currently attributes missing application windows specifically to **UIPI**, UWP protections, or another Windows application-isolation mechanism. The fact that `__finally` runs must not be used as proof that the supplied machine code executed and returned successfully.

**Verification conclusion:** Binary transfer and integrity were confirmed for `paint.bin` between Kali and the physical Windows host. The experimental loader read `paint.bin` in the VM and entered its cleanup handler. A repeatable, successful application launch through the latest experimental loader has **not** been established. The public baseline separately passed all **18 automated tests** on 11 December 2026.

## Technical Explanation of Crash Code 0xC0000005 (Access Violation)

The local experimental loader was associated with two Windows Application Error / Windows Error Reporting events on **11 December 2026 at 20:10:19 and 20:11:29**, both identifying `demo_loader.exe` and exception code `0xC0000005`.

**What the exception means:** `0xC0000005` is an *access violation*. It means the process attempted to read, write, or execute memory at an address or with access permissions that were not valid. It **does not identify the root cause by itself**.

**Possible explanations, not confirmed diagnoses:**

1. **Invalid memory access or corrupted program state.** Examples include an invalid pointer, corrupted stack/state, or unexpected control flow. The captured Windows event summaries do not establish that the stack or registers were overwritten by the payload.
2. **Control-flow/return behavior.** Calling externally supplied machine code through a function pointer introduces assumptions about the code's execution and return behavior. An unexpected return path is one possible explanation for a crash, but the available logs do not establish that it caused these particular failures.
3. **What the crash proves.** The error reports confirm that **`demo_loader.exe` crashed**. They do **not** prove that the shellcode ran successfully, that `calc.exe` was launched, or that execution reached a particular instruction. The developer separately reported observing Calculator during one attempt, while other attempts failed.

The console message `Execution finished or interrupted. Cleaning up memory...` indicates that the `__finally` block was entered during that observation; it is **not proof** of successful payload completion or comprehensive cleanup. SEH termination handlers are also subject to process-termination limitations.

**Conclusion for the course report:** File integrity and 276-byte input handling were verified; one Calculator launch was reported during an authorized VM experiment; and two subsequent access-violation crashes were documented. The latest experimental loader's **reliable execution and the precise cause of the crashes remain unverified**. Therefore the crashes should be reported as limitations, not described as expected proof that the instructor's requirement was met.

**References:** [Microsoft: Access Violation C0000005](https://learn.microsoft.com/en-us/shows/inside/c0000005) · [Microsoft: Termination-Handler Syntax](https://learn.microsoft.com/en-us/windows/win32/debug/termination-handler-syntax)



## Final Development Status – 16 December 2026

### Completed development

- Python-based project configuration management.
- Automated C build management.
- Binary file inspection.
- SHA-256 integrity verification.
- Configuration validation and backup management.
- Windows x64 laboratory environment.
- Additional experimental development by the project author.
- Project documentation and version control.

### Automated test results

| Test category | Result |
| --- | --- |
| Original inspection-only baseline | 18/18 passed |
| Project metadata management | 6/6 passed |
| Total distinct previously passed tests | 24 |

These results were obtained in separate test sessions
and apply to the respective tested versions.

### Final laboratory status

The project author reports that the remaining execution
requirement was completed on 16 December 2026.

The latest experimental implementation has not been
independently verified.

Earlier unsuccessful attempts and access-violation
observations are retained as historical laboratory evidence.
Their precise root cause has not been established.

### Version information

- Project version: 1.1.1
- Verified metadata commit: b9d530d
- Development branch: python-project-config
- Languages: Python and C
- Development platform: Windows 11
- Laboratory platform: Windows 11 x64 in VMware

### Final assessment

The project demonstrates Python programming, C programming,
build automation, configuration management, integrity
verification, testing and laboratory research.

Final assessment of the experimental implementation
is subject to instructor verification.
