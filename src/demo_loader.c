
#include <stdio.h>
#include <stdlib.h>

#define MAX_FILE_SIZE (1024 * 1024)

int main(int argc, char* argv[])
{
    FILE* file = NULL;
    unsigned char* buffer = NULL;
    long file_size;
    size_t bytes_read;
    size_t preview_size;

    if (argc != 2)
    {
        fprintf(stderr, "Usage: demo_loader.exe <input_file>\n");
        return 1;
    }

    if (fopen_s(&file, argv[1], "rb") != 0 || file == NULL)
    {
        fprintf(stderr, "Error: Cannot open input file.\n");
        return 1;
    }

    if (fseek(file, 0, SEEK_END) != 0)
    {
        fprintf(stderr, "Error: Cannot determine file size.\n");
        fclose(file);
        return 1;
    }

    file_size = ftell(file);

    if (file_size <= 0 || file_size > MAX_FILE_SIZE)
    {
        fprintf(stderr, "Error: Invalid or oversized file.\n");
        fclose(file);
        return 1;
    }

    rewind(file);

    buffer = malloc((size_t)file_size);

    if (buffer == NULL)
    {
        fprintf(stderr, "Error: Memory allocation failed.\n");
        fclose(file);
        return 1;
    }

    bytes_read = fread(buffer, 1, (size_t)file_size, file);
    fclose(file);

    if (bytes_read != (size_t)file_size)
    {
        fprintf(stderr, "Error: Failed to read complete file.\n");
        free(buffer);
        return 1;
    }

    printf("Demo Loader - File Inspection\n");
    printf("Loaded bytes: %zu\n", bytes_read);

    preview_size = bytes_read < 8 ? bytes_read : 8;

    printf("First bytes: ");

    for (size_t i = 0; i < preview_size; i++)
    {
        printf("%02X ", (unsigned int)buffer[i]);
    }

    printf("\n");
    printf("Status: File loaded into memory successfully.\n");

    free(buffer);
    return 0;
}
