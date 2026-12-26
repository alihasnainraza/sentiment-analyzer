"""Lexicon-based sentiment analyzer (positive / negative / neutral)."""

from .core import SentimentResult, WordScore, analyze, tokenize

__all__ = ["SentimentResult", "WordScore", "analyze", "tokenize"]
__version__ = "1.0.0"
