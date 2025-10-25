from cs50 import get_string


def main():
    # Get text input from user
    text = get_string("Text: ")

    # Count letters, words, and sentences
    letters = count_letters(text)
    words = count_words(text)
    sentences = count_sentences(text)

    # Calculate Coleman-Liau index
    # L = average number of letters per 100 words
    # S = average number of sentences per 100 words
    L = (letters / words) * 100
    S = (sentences / words) * 100

    # Coleman-Liau formula: 0.0588 * L - 0.296 * S - 15.8
    index = 0.0588 * L - 0.296 * S - 15.8

    # Round to nearest integer
    grade = round(index)

    # Output the grade level
    if grade < 1:
        print("Before Grade 1")
    elif grade >= 16:
        print("Grade 16+")
    else:
        print(f"Grade {grade}")


def count_letters(text):
    """Count the number of letters in the text"""
    count = 0
    for char in text:
        if char.isalpha():
            count += 1
    return count


def count_words(text):
    """Count the number of words in the text"""
    # Words are separated by spaces
    return len(text.split())


def count_sentences(text):
    """Count the number of sentences in the text"""
    count = 0
    for char in text:
        if char in ['.', '!', '?']:
            count += 1
    return count


if __name__ == "__main__":
    main()
