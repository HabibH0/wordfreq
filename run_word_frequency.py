"""CLI script to print the k most frequent words in a .txt file."""

from __future__ import annotations

import argparse

from word_frequency import top_k_words_from_file

file = "sample3.txt"
n = 50

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze a text file and print the k most frequent words."
    )
    parser.add_argument(
        "file_path",
        nargs="?",
        default=file,
        help="Path to the .txt file (default: sample_text.txt)",
    )
    parser.add_argument(
        "k",
        nargs="?",
        type=int,
        default=n,
        help="Number of most frequent words to show (default: 5)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    top_words = top_k_words_from_file(args.file_path, args.k)

    print(f"Top {args.k} words in {args.file_path}:")
    for word, count in top_words:
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
