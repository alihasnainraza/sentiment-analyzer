"""Core sentiment analysis engine.

Technique (stated honestly): this is a *lexicon-based* analyzer, not a
trained machine-learning model. Every known sentiment word has a
weight in :mod:`sentiment_analyzer.lexicon`. The engine tokenizes the
text, applies negation ("not good") and intensifiers ("very good"),
and combines the weights into one score between -1 and +1.

That makes it fast, transparent (you can see exactly which words drove
the result), and free to run with no API key — a good first step
before learning trained models such as Naive Bayes or transformers.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field

from .lexicon import INTENSIFIERS, LEXICON, NEGATIONS

_TOKEN_RE = re.compile(r"[a-z]+(?:'[a-z]+)?")

#: Scores with an absolute value below this are labelled "neutral".
NEUTRAL_THRESHOLD = 0.1

#: How many words after a negation it can still flip ("not very good").
_NEGATION_WINDOW = 3


@dataclass(frozen=True)
class WordScore:
    """One sentiment word found in the text and its contribution."""

    word: str
    base_weight: float
    contribution: float
    negated: bool = False


@dataclass(frozen=True)
class SentimentResult:
    """The full result of analyzing one piece of text."""

    text: str
    label: str  # "positive", "negative" or "neutral"
    score: float  # normalized score in the range [-1, 1]
    confidence: float  # 0..1, how strong the evidence is
    matched_words: tuple[WordScore, ...] = field(default_factory=tuple)

    def summary(self) -> str:
        """Return a short human-readable summary line."""
        return (
            f"{self.label.capitalize()} "
            f"(score {self.score:+.2f}, confidence {self.confidence:.0%})"
        )


def tokenize(text: str) -> list[str]:
    """Split text into lowercase word tokens, keeping contractions."""
    return _TOKEN_RE.findall(text.lower())


def analyze(text: str) -> SentimentResult:
    """Analyze the sentiment of ``text``.

    >>> analyze("I love this, it is excellent!").label
    'positive'
    >>> analyze("This is terrible and slow.").label
    'negative'
    >>> analyze("The meeting is at 3 pm.").label
    'neutral'
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    tokens = tokenize(text)
    matched: list[WordScore] = []
    negation_left = 0
    multiplier = 1.0

    for token in tokens:
        if token in NEGATIONS:
            negation_left = _NEGATION_WINDOW
            continue
        if token in INTENSIFIERS:
            multiplier *= INTENSIFIERS[token]
            if negation_left:
                negation_left -= 1
            continue
        if token in LEXICON:
            base = LEXICON[token]
            contribution = base * multiplier
            negated = negation_left > 0
            if negated:
                # "not good" flips sign, slightly softened because a
                # negation is usually weaker than the opposite word.
                contribution *= -0.9
            matched.append(
                WordScore(
                    word=token,
                    base_weight=base,
                    contribution=round(contribution, 3),
                    negated=negated,
                )
            )
            negation_left = 0
            multiplier = 1.0
            continue
        if negation_left:
            negation_left -= 1
        multiplier = 1.0

    raw = sum(word.contribution for word in matched)
    # Squash the raw sum into [-1, 1]; more evidence moves the score
    # closer to the extremes without ever passing them.
    score = math.tanh(raw / 4.0) if matched else 0.0
    confidence = min(1.0, abs(raw) / 6.0) if matched else 0.0

    if score > NEUTRAL_THRESHOLD:
        label = "positive"
    elif score < -NEUTRAL_THRESHOLD:
        label = "negative"
    else:
        label = "neutral"

    return SentimentResult(
        text=text,
        label=label,
        score=round(score, 4),
        confidence=round(confidence, 4),
        matched_words=tuple(matched),
    )
