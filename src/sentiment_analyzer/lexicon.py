"""Sentiment lexicon: words with a polarity weight.

Positive weights mean a positive feeling, negative weights mean a
negative feeling. The size of the number is the strength of the word,
so ``excellent`` (+3) counts more than ``good`` (+2).
"""

from __future__ import annotations

LEXICON: dict[str, float] = {
    # --- Positive words ---
    "amazing": 3.0,
    "awesome": 3.0,
    "best": 3.0,
    "brilliant": 3.0,
    "excellent": 3.0,
    "fantastic": 3.0,
    "love": 3.0,
    "loved": 3.0,
    "perfect": 3.0,
    "wonderful": 3.0,
    "beautiful": 2.5,
    "great": 2.5,
    "happy": 2.5,
    "impressive": 2.5,
    "recommend": 2.5,
    "enjoy": 2.0,
    "enjoyed": 2.0,
    "fun": 2.0,
    "glad": 2.0,
    "good": 2.0,
    "helpful": 2.0,
    "like": 2.0,
    "liked": 2.0,
    "nice": 2.0,
    "pleased": 2.0,
    "satisfied": 2.0,
    "smart": 2.0,
    "success": 2.0,
    "successful": 2.0,
    "thanks": 2.0,
    "thank": 1.5,
    "fast": 1.5,
    "easy": 1.5,
    "interesting": 1.5,
    "useful": 1.5,
    "better": 1.5,
    "cool": 1.5,
    "fine": 1.0,
    "okay": 1.0,
    "ok": 1.0,
    # --- Negative words ---
    "awful": -3.0,
    "hate": -3.0,
    "hated": -3.0,
    "horrible": -3.0,
    "terrible": -3.0,
    "worst": -3.0,
    "angry": -2.5,
    "broken": -2.5,
    "disappointed": -2.5,
    "disappointing": -2.5,
    "fail": -2.5,
    "failed": -2.5,
    "failure": -2.5,
    "poor": -2.5,
    "useless": -2.5,
    "bad": -2.0,
    "boring": -2.0,
    "bug": -2.0,
    "difficult": -2.0,
    "error": -2.0,
    "problem": -2.0,
    "sad": -2.0,
    "slow": -2.0,
    "ugly": -2.0,
    "annoying": -2.0,
    "confusing": -1.5,
    "hard": -1.5,
    "late": -1.5,
    "weak": -1.5,
    "wrong": -1.5,
    "expensive": -1.0,
}

#: Words that flip the meaning of the next sentiment word,
#: e.g. "not good" becomes negative and "not bad" becomes positive.
NEGATIONS: frozenset[str] = frozenset(
    {"not", "no", "never", "cannot", "can't", "don't", "doesn't",
     "didn't", "isn't", "wasn't", "won't", "n't"}
)

#: Words that make the next sentiment word stronger or weaker.
INTENSIFIERS: dict[str, float] = {
    "extremely": 2.0,
    "very": 1.5,
    "really": 1.5,
    "so": 1.3,
    "quite": 1.2,
    "slightly": 0.5,
    "somewhat": 0.7,
}
