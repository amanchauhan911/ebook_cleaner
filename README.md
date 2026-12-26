# ebook-cleaner

A small CLI tool that strips injected ad links (and their visible text) from PDF ebooks. The input file is never modified; output is written to a new file.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)

Dependencies are managed with `uv` (see `pyproject.toml` / `uv.lock`):

- `pymupdf` — PDF link inspection, deletion and redaction
- `beautifulsoup4` — EPUB/XHTML processing (planned)
- `lxml` — OPF/NCX parsing (planned)

## Setup

```bash
uv sync
```

## Usage

```bash
uv run ebook-cleaner <src.pdf> <dst.pdf>
```

Example:

```bash
uv run ebook-cleaner test/The_Art_of_Seductions.pdf cleaned.pdf
```

- `src` — input PDF (read-only, never modified)
- `dst` — output PDF to create

## How it works

For every page in the PDF, `ebook_cleaner.pdf.clean_pdf`:

1. Finds link annotations whose URI contains a blocked domain.
2. Deletes those link annotations.
3. Redacts the link's rectangle, removing the visible ad text (e.g. `OceanofPDF.com`).
4. Saves the document with `garbage=4, deflate=True`.

Blocked domains are currently defined in `src/ebook_cleaner/cli.py`:

```python
BLOCKED = ["oceanofpdf.com"]
```

## Project layout

```text
src/ebook_cleaner/
  __init__.py   # package placeholder
  cli.py        # argparse CLI entry point
  pdf.py        # PDF cleaning logic
test/
  The_Art_of_Seductions.pdf  # sample input
```

## Not yet implemented

- EPUB cleaning (dependencies are already listed)
- Config file for blocked domains (currently hardcoded)
- CLI safety checks: missing input, `src == dst`, existing output file (see TODOs in `cli.py`)
