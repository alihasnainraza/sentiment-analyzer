"""Tests for the sentiment analyzer core engine."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sentiment_analyzer import analyze, tokenize  # noqa: E402


class TestTokenize(unittest.TestCase):
    def test_lowercases_and_strips_punctuation(self):
        self.assertEqual(
            tokenize("Hello, WORLD! It's great."),
            ["hello", "world", "it's", "great"],
        )

    def test_empty_text(self):
        self.assertEqual(tokenize(""), [])


class TestAnalyze(unittest.TestCase):
    def test_positive_text(self):
        result = analyze("I love this, it is excellent and helpful!")
        self.assertEqual(result.label, "positive")
        self.assertGreater(result.score, 0.5)

    def test_negative_text(self):
        result = analyze("This is terrible, slow and boring.")
        self.assertEqual(result.label, "negative")
        self.assertLess(result.score, -0.5)

    def test_neutral_text_without_sentiment_words(self):
        result = analyze("The meeting is at 3 pm on Tuesday.")
        self.assertEqual(result.label, "neutral")
        self.assertEqual(result.score, 0.0)
        self.assertEqual(result.matched_words, ())

    def test_negation_flips_positive_word(self):
        self.assertEqual(analyze("This is not good.").label, "negative")

    def test_negation_flips_negative_word(self):
        self.assertEqual(analyze("Honestly, it is not bad.").label, "positive")

    def test_intensifier_strengthens_score(self):
        plain = analyze("The food was good.")
        strong = analyze("The food was very good.")
        self.assertGreater(strong.score, plain.score)

    def test_mixed_text_reports_both_sides(self):
        result = analyze("The design is beautiful but the app is slow.")
        words = {word.word for word in result.matched_words}
        self.assertEqual(words, {"beautiful", "slow"})

    def test_score_stays_within_range(self):
        result = analyze("amazing excellent fantastic wonderful perfect " * 5)
        self.assertLessEqual(result.score, 1.0)
        self.assertGreaterEqual(result.score, -1.0)
        self.assertLessEqual(result.confidence, 1.0)

    def test_rejects_non_string_input(self):
        with self.assertRaises(TypeError):
            analyze(123)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
