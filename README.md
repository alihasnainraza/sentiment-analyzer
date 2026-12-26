# 😊 Sentiment Analyzer

Type any sentence and find out whether it sounds **positive**,
**negative** or **neutral** — with a score, a confidence value, and
the exact words that drove the result.

Built by **Ali Hasnain Raza**, BS Artificial Intelligence student at
the University of Southern Punjab, Pakistan. Day 2 of my daily AI
project series.

## How it works

This is a **lexicon-based** sentiment analyzer — stated honestly, it
is not a trained machine-learning model. It works in four steps:

1. **Tokenize** — the text is split into lowercase words.
2. **Look up** — each word is checked against a built-in lexicon
   where sentiment words carry a weight (`excellent` = +3,
   `good` = +2, `bad` = −2, `terrible` = −3).
3. **Adjust** — negations flip the next sentiment word
   ("not good" → negative, "not bad" → positive) and intensifiers
   scale it ("very good" counts more than "good").
4. **Score** — the weights are combined and squashed into a score
   between −1 and +1, then labelled positive, negative or neutral.

Because every step is visible, the result is fully explainable: the
tool lists each matched word and its contribution. It uses only the
Python standard library, so it is fast, free to run, and needs no
API key.

## Run it

```bash
# Analyze one sentence
PYTHONPATH=src python -m sentiment_analyzer.cli "I love this product, it is excellent!"

# Machine-readable output
PYTHONPATH=src python -m sentiment_analyzer.cli --json "Not bad at all"

# Interactive mode — type sentences one by one
PYTHONPATH=src python -m sentiment_analyzer.cli
```

Example output:

```text
Positive (score +0.91, confidence 100%)
Words that drove the result:
  love: +3.00
  excellent: +3.00
```

## Run the tests

```bash
python -m unittest discover tests -v
```

## Project structure

```text
sentiment-analyzer/
├── requirements.txt        # no dependencies — standard library only
├── src/sentiment_analyzer/
│   ├── core.py             # tokenizer, scoring, negation handling
│   ├── lexicon.py          # sentiment words and their weights
│   └── cli.py              # command-line interface
├── tests/test_core.py
└── content/content_pack.md # voiceover script + social post drafts
```

## Limitations

- English text only, and only words in the lexicon are recognised.
- Sarcasm and context ("great, another delay") can fool it — that is
  exactly what trained models learn to handle better.

## Roadmap

- [ ] Train a Naive Bayes classifier on labelled reviews and compare
- [ ] Roman Urdu sentiment words (acha, bura, zabardast…)
- [ ] Analyze a whole file of comments and chart the results
- [ ] Simple web interface

## Connect

- GitHub: https://github.com/alihasnainraza
