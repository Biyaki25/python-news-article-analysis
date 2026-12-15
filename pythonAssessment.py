"""
pythonAssessment.py

Summative Lab: Analyze a News Article
-------------------------------------
Text-analysis helpers for a news article:
    - count_specific_word:           how many times a given word appears
    - identify_most_common_word:     the most frequently used word
    - calculate_average_word_length: average length of the words (float)
    - count_paragraphs:              number of paragraphs (int)
    - count_sentences:               number of sentences (int)

Words are matched case-insensitively. Punctuation is ignored when finding
words, so "Pie," and "pie" count as the same word.
"""

import re

# A "word" is a run of letters/digits, optionally joined by an apostrophe
# (so "isn't" and "ACME's" stay single words).
WORD_PATTERN = re.compile(r"\b[a-zA-Z0-9]+(?:['’][a-zA-Z0-9]+)*\b")


def _get_words(text):
    """Return a list of lowercase words found in text."""
    if not text:
        return []
    return [word.lower() for word in WORD_PATTERN.findall(text)]


def count_specific_word(text, search_word):
    """Return how many times search_word appears in text as a whole word
    (case-insensitive)."""
    if not text or not search_word:
        return 0

    target = search_word.strip().lower()
    count = 0
    for word in _get_words(text):
        if word == target:
            count += 1
        else:
            continue
    return count


def identify_most_common_word(text):
    """Return the most common word in text (lowercase).

    On a tie, the word that appears first in the text wins.
    Returns None if the text contains no words.
    """
    words = _get_words(text)
    if not words:
        return None

    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    most_common = None
    highest = 0
    for word, count in counts.items():  # dicts keep insertion order
        if count > highest:
            most_common = word
            highest = count
    return most_common


def calculate_average_word_length(text):
    """Return the average word length in text as a float (0.0 if no words)."""
    words = _get_words(text)
    if not words:
        return 0.0
    else:
        total_letters = sum(len(word) for word in words)
        return float(total_letters / len(words))


def count_paragraphs(text):
    """Return the number of paragraphs in text as an int.

    Paragraphs are blocks of text separated by one or more blank lines.
    """
    if not text or not text.strip():
        return 0

    blocks = re.split(r"\n\s*\n", text.strip())
    count = 0
    index = 0
    while index < len(blocks):
        if blocks[index].strip():
            count += 1
        index += 1
    return count


def count_sentences(text):
    """Return the number of sentences in text as an int.

    A sentence ends with '.', '!' or '?' (a run like '?!' or '...' counts
    once). Trailing text with no end punctuation also counts as a sentence.
    """
    if not text or not text.strip():
        return 0

    pieces = re.split(r"[.!?]+", text)
    count = 0
    for piece in pieces:
        if piece.strip():
            count += 1
    return count


def load_article(file_path):
    """Read the article from a text file. Returns an empty string if the
    file cannot be found."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Could not find '{file_path}'.")
        return ""


def main():
    article = load_article("news_article.txt")
    if not article:
        print("No article text to analyze.")
        return

    print("=== News Article Analysis ===")
    print(f"Paragraphs:          {count_paragraphs(article)}")
    print(f"Sentences:           {count_sentences(article)}")
    print(f"Most common word:    {identify_most_common_word(article)}")
    print(f"Average word length: {calculate_average_word_length(article):.2f}")

    # Let the user search for words until they enter a blank line.
    while True:
        search_word = input("\nEnter a word to count (or press Enter to quit): ").strip()
        if search_word == "":
            print("Goodbye!")
            break
        else:
            occurrences = count_specific_word(article, search_word)
            print(f"'{search_word}' appears {occurrences} time(s).")


if __name__ == "__main__":
    main()
