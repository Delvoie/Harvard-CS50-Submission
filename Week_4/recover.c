// Recovers JPEGs from a forensic image

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// Block size for FAT file system
const int BLOCK_SIZE = 512;

int main(int argc, char *argv[])
{
    // Check command-line arguments
    if (argc != 2)
    {
        printf("Usage: ./recover IMAGE\n");
        return 1;
    }

    // Open forensic image for reading
    FILE *input = fopen(argv[1], "r");
    if (input == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    // Buffer to store one block of data
    uint8_t buffer[BLOCK_SIZE];

    // File pointer for output JPEG files
    FILE *output = NULL;

    // Counter for naming JPEG files
    int jpeg_count = 0;

    // Filename buffer
    char filename[8];

    // Read through the forensic image block by block
    while (fread(buffer, BLOCK_SIZE, 1, input) == 1)
    {
        // Check if this block starts with a JPEG signature
        // First three bytes: 0xff 0xd8 0xff
        // Fourth byte: 0xe0 through 0xef (first four bits are 1110)
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff &&
            (buffer[3] & 0xf0) == 0xe0)
        {
            // If we were already writing to a JPEG, close it
            if (output != NULL)
            {
                fclose(output);
            }

            // Create new JPEG filename
            sprintf(filename, "%03i.jpg", jpeg_count);

            // Open new JPEG file for writing
            output = fopen(filename, "w");
            if (output == NULL)
            {
                fclose(input);
                printf("Could not create output file.\n");
                return 1;
            }

            // Increment counter for next JPEG
            jpeg_count++;
        }

        // If we have an open output file, write the current block to it
        if (output != NULL)
        {
            fwrite(buffer, BLOCK_SIZE, 1, output);
        }
    }

    // Close any remaining files
    if (output != NULL)
    {
        fclose(output);
    }
    fclose(input);

    return 0;
}
