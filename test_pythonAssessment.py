"""Tests for pythonAssessment.py. Run with: python3 -m unittest test_pythonAssessment.py"""

import unittest

from pythonAssessment import (
    calculate_average_word_length,
    count_paragraphs,
    count_sentences,
    count_specific_word,
    identify_most_common_word,
    load_article,
)

SAMPLE = "This is a test. This test is simple."


class TestCountSpecificWord(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(count_specific_word(SAMPLE, "test"), 2)

    def test_case_insensitive(self):
        self.assertEqual(count_specific_word("Apple apple APPLE", "apple"), 3)

    def test_whole_words_only(self):
        self.assertEqual(count_specific_word("pie pies pier", "pie"), 1)

    def test_ignores_punctuation(self):
        self.assertEqual(count_specific_word("Pie, pie! (pie)", "pie"), 3)

    def test_missing_word(self):
        self.assertEqual(count_specific_word(SAMPLE, "banana"), 0)

    def test_empty(self):
        self.assertEqual(count_specific_word("", "test"), 0)


class TestMostCommonWord(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(identify_most_common_word("apple pie apple"), "apple")

    def test_tie_returns_first_seen(self):
        self.assertEqual(identify_most_common_word(SAMPLE), "this")

    def test_case_insensitive(self):
        self.assertEqual(identify_most_common_word("Pie pie PIE apple"), "pie")

    def test_empty(self):
        self.assertIsNone(identify_most_common_word(""))


class TestAverageWordLength(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(calculate_average_word_length("Hello world, hi!"), 4.0)

    def test_returns_float(self):
        self.assertIsInstance(calculate_average_word_length("ab cd"), float)

    def test_fractional(self):
        self.assertAlmostEqual(calculate_average_word_length("a bb"), 1.5)

    def test_empty(self):
        self.assertEqual(calculate_average_word_length(""), 0.0)


class TestCountParagraphs(unittest.TestCase):
    def test_two(self):
        self.assertEqual(count_paragraphs("One.\n\nTwo."), 2)

    def test_single(self):
        self.assertEqual(count_paragraphs("Just one paragraph."), 1)

    def test_codegrade_examples(self):
        self.assertEqual(count_paragraphs("This is a test.\n\nThis is only a test."), 2)
        self.assertEqual(count_paragraphs("apple apple banana\n\nbanana banana\n\nbanana"), 3)

    def test_returns_int(self):
        self.assertIsInstance(count_paragraphs("One."), int)

    def test_empty(self):
        self.assertEqual(count_paragraphs(""), 1)


class TestCountSentences(unittest.TestCase):
    def test_mixed_punctuation(self):
        self.assertEqual(count_sentences("Hi. How are you? Great!"), 3)

    def test_repeated_punctuation(self):
        self.assertEqual(count_sentences("Wait... What?! OK."), 3)

    def test_no_final_punctuation(self):
        self.assertEqual(count_sentences("One. Two"), 2)

    def test_codegrade_examples(self):
        self.assertEqual(count_sentences("This is a test. This is only a test."), 2)
        self.assertEqual(count_sentences("Hello world. How are you? I'm fine, thanks."), 3)

    def test_returns_int(self):
        self.assertIsInstance(count_sentences(SAMPLE), int)

    def test_empty(self):
        self.assertEqual(count_sentences(""), 0)


class TestArticle(unittest.TestCase):
    def setUp(self):
        self.article = load_article("news_article.txt")

    def test_article_results(self):
        self.assertEqual(count_paragraphs(self.article), 19)
        self.assertEqual(identify_most_common_word(self.article), "the")
        self.assertEqual(count_specific_word(self.article, "apple"), 16)


if __name__ == "__main__":
    unittest.main()
