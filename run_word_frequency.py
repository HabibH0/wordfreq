"""CLI script to print the k most frequent words in a .txt file."""

from __future__ import annotations

import argparse

from word_frequency import top_k_words_from_file, search_word_in_file

file = "sample3.txt"
n = 50
word = ""  # Set a word here to search for it, or leave empty to show top k words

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
    parser.add_argument(
        "--search",
        "-s",
        type=str,
        help="Search for a specific word and show its count",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    search_word = args.search or word

    if search_word:
        count = search_word_in_file(args.file_path, search_word)
        print(f"The word '{search_word}' appears {count} time(s) in {args.file_path}")
    else:
        top_words = top_k_words_from_file(args.file_path, args.k)
        print(f"Top {args.k} words in {args.file_path}:")
        for word, count in top_words:
            print(f"{word}: {count}")


if __name__ == "__main__":
    main()
