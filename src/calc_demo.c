
#define _CRT_SECURE_NO_WARNINGS

#include <windows.h>
#include <stdio.h>
#include <string.h>
#include <wchar.h>

#define DEMO_MARKER "CALC-DEMO-V1"

int main(int argc, char* argv[])
{
    FILE* file = NULL;
    char buffer[sizeof(DEMO_MARKER)] = {0};
    wchar_t system_dir[MAX_PATH];
    wchar_t calculator[MAX_PATH];

    STARTUPINFOW startup = {0};
    PROCESS_INFORMATION process = {0};

    if (argc != 2)
    {
        fprintf(stderr, "Usage: calc_demo.exe <demo.bin>\n");
        return 1;
    }

    if (fopen_s(&file, argv[1], "rb") != 0 || file == NULL)
    {
        fprintf(stderr, "Error: Cannot open demo file.\n");
        return 1;
    }

    size_t bytes_read = fread(buffer, 1, sizeof(buffer), file);
    int read_error = ferror(file);
    fclose(file);

    if (read_error ||
        bytes_read != sizeof(DEMO_MARKER) - 1 ||
        memcmp(buffer, DEMO_MARKER, sizeof(DEMO_MARKER) - 1) != 0)
    {
        fprintf(stderr, "Error: Unsupported demo file.\n");
        return 1;
    }

    DWORD length = GetSystemDirectoryW(system_dir, MAX_PATH);

    if (length == 0 || length >= MAX_PATH)
    {
        fprintf(stderr, "Error: Cannot find Windows system directory.\n");
        return 1;
    }

    if (swprintf_s(
            calculator,
            MAX_PATH,
            L"%ls\\calc.exe",
            system_dir
        ) < 0)
    {
        fprintf(stderr, "Error: Cannot construct calculator path.\n");
        return 1;
    }

    startup.cb = sizeof(startup);

    if (!CreateProcessW(
            calculator,
            NULL,
            NULL,
            NULL,
            FALSE,
            0,
            NULL,
            NULL,
            &startup,
            &process))
    {
        fprintf(stderr, "Error: Cannot start Calculator.\n");
        return 1;
    }

    CloseHandle(process.hThread);
    CloseHandle(process.hProcess);

    printf("Demo file accepted.\n");
    printf("Windows Calculator started successfully.\n");

    return 0;
}
