import argparse
from pathlib import Path

from ebook_cleaner.pdf import clean_pdf

BLOCKED = ["oceanofpdf.com"]  # hardcoded for now; config file comes later


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Strip injected ad links from a PDF."
    )
    parser.add_argument("src", type=Path, help="input PDF (never modified)")
    parser.add_argument("dst", type=Path, help="output PDF (new file)")
    args = parser.parse_args()

    # TODO 1: if src doesn't exist -> parser.error("...")
    # TODO 2: if src == dst -> refuse. We never write in-place.
    # TODO 3: if dst already exists -> refuse or ask. Your call.

    clean_pdf(args.src, args.dst, BLOCKED)
    print(f"written: {args.dst}")


if __name__ == "__main__":
    main()