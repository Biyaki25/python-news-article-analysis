# News Article Analysis (Python)

Summative Lab: a Python script that analyzes the text of a news article.

## Features
`pythonAssessment.py` provides:

| Function | Returns |
|---|---|
| `count_specific_word(text, search_word)` | Number of times a word appears (whole words, case-insensitive) |
| `identify_most_common_word(text)` | The most frequent word (lowercase) |
| `calculate_average_word_length(text)` | Average word length as a float |
| `count_paragraphs(text)` | Number of paragraphs (blocks separated by blank lines) |
| `count_sentences(text)` | Number of sentences (ending in `.`, `!` or `?`) |

## Usage
```bash
python3 pythonAssessment.py
```
Prints an analysis of `news_article.txt`, then lets you search for words until you press Enter on an empty line.

## Tests
```bash
python3 -m unittest test_pythonAssessment.py
```
