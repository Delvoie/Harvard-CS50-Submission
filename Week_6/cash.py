from cs50 import get_float


def main():
    # Prompt user for change owed (must be non-negative)
    while True:
        dollars = get_float("Change owed: ")
        if dollars >= 0:
            break

    # Convert dollars to cents to avoid floating-point precision issues
    cents = round(dollars * 100)

    # Calculate minimum number of coins needed
    coins = 0

    # Quarters (25 cents)
    coins += cents // 25
    cents %= 25

    # Dimes (10 cents)
    coins += cents // 10
    cents %= 10

    # Nickels (5 cents)
    coins += cents // 5
    cents %= 5

    # Pennies (1 cent)
    coins += cents

    # Print the minimum number of coins
    print(coins)


if __name__ == "__main__":
    main()
