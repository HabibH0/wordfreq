"""Utilities for finding the k most frequent words in a text file."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

WORD_PATTERN = re.compile(r"[A-Za-z0-9']+")
STOPWORDS = {
    "i","me","my","myself","we","our","ours","ourselves",
    "you","your","yours","yourself","yourselves",
    "he","him","his","himself","she","her","hers","herself",
    "it","its","itself","they","them","their","theirs","themselves",
    "what","which","who","whom","this","that","these","those",
    "am","is","are","was","were","be","been","being",
    "have","has","had","having","do","does","did","doing",
    "a","an","the","and","but","if","or","because","as","until","while",
    "of","at","by","for","with","about","against","between","into","through",
    "during","before","after","above","below","to","from","up","down","in",
    "out","on","off","over","under","again","further","then","once",
    "here","there","when","where","why","how",
    "all","any","both","each","few","more","most","other","some","such",
    "no","nor","not","only","own","same","so","than","too","very",
    "can","will","just","don","should","now"
}



def top_k_words_from_file(file_path: str | Path, k: int) -> list[tuple[str, int]]:
    """Return the k most frequent words in a text file.

    Words are normalized to lowercase.
    """
    if k <= 0:
        raise ValueError("k must be a positive integer.")

    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    text = path.read_text(encoding="utf-8")
    words = [
        word.lower()
        for word in WORD_PATTERN.findall(text)
        if word.lower() not in STOPWORDS
        and len(word) > 2
        and not word.isdigit()
    ]
    counts = Counter(words)
    return counts.most_common(k)


def search_word_in_file(file_path: str | Path, search_word: str) -> int:
    """Search for a specific word in a text file and return its count.

    The search is case-insensitive and uses the same word extraction
    pattern as top_k_words_from_file.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    text = path.read_text(encoding="utf-8")
    words = [word.lower() for word in WORD_PATTERN.findall(text)]

    search_word_lower = search_word.lower()
    count = words.count(search_word_lower)

    return count
