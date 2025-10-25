#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // Prompt user for change owed (in cents)
    int cents;
    do
    {
        cents = get_int("Change owed: ");
    }
    while (cents < 0);

    // Calculate the minimum number of coins needed
    int coins = 0;

    // Calculate number of quarters (25 cents)
    while (cents >= 25)
    {
        cents -= 25;
        coins++;
    }

    // Calculate number of dimes (10 cents)
    while (cents >= 10)
    {
        cents -= 10;
        coins++;
    }

    // Calculate number of nickels (5 cents)
    while (cents >= 5)
    {
        cents -= 5;
        coins++;
    }

    // Calculate number of pennies (1 cent)
    while (cents >= 1)
    {
        cents -= 1;
        coins++;
    }

    // Print the minimum number of coins
    printf("%i\n", coins);
}
