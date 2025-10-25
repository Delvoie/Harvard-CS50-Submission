#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

bool only_digits(string s);
char rotate(char c, int k);

int main(int argc, string argv[])
{
    // Check if user provided exactly one command-line argument
    if (argc != 2)
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    // Check if the command-line argument contains only digits
    if (!only_digits(argv[1]))
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    // Convert the command-line argument to an integer
    int k = atoi(argv[1]);

    // Prompt user for plaintext
    string plaintext = get_string("plaintext:  ");

    // Print ciphertext header
    printf("ciphertext: ");

    // Iterate over each character in plaintext
    for (int i = 0, n = strlen(plaintext); i < n; i++)
    {
        // Rotate the character and print it
        printf("%c", rotate(plaintext[i], k));
    }

    // Print newline
    printf("\n");

    return 0;
}

// Function to check if string contains only digits
bool only_digits(string s)
{
    for (int i = 0, n = strlen(s); i < n; i++)
    {
        if (!isdigit(s[i]))
        {
            return false;
        }
    }
    return true;
}

// Function to rotate a character by k positions
char rotate(char c, int k)
{
    // Check if character is a letter
    if (!isalpha(c))
    {
        return c;
    }

    // Determine if uppercase or lowercase
    if (isupper(c))
    {
        // Rotate uppercase letter
        // Convert to 0-25, add k, mod 26, convert back to ASCII
        return ((c - 'A' + k) % 26) + 'A';
    }
    else
    {
        // Rotate lowercase letter
        // Convert to 0-25, add k, mod 26, convert back to ASCII
        return ((c - 'a' + k) % 26) + 'a';
    }
}
