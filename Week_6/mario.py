from cs50 import get_int


def main():
    # Prompt user for height between 1 and 8
    height = get_height()

    # Build the pyramid
    build_pyramid(height)


def get_height():
    """Prompt user for a height between 1 and 8, inclusive"""
    while True:
        height = get_int("Height: ")
        if height >= 1 and height <= 8:
            return height

#height parameter
def build_pyramid(height):
    """Print a right-aligned pyramid of the given height"""
    for i in range(1, height + 1):
        # Print spaces for alignment
        print(" " * (height - i), end="")
        # Print hashes
        print("#" * i)

#read main
if __name__ == "__main__":
    main()
