#!/usr/bin/env python3
"""Extract a text-based PDF to UTF-8 Markdown using PyMuPDF's layout engine.

Setup and usage (from the project directory)::

    python -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python extract_pdf_to_md.py
    .venv/bin/python extract_pdf_to_md.py input.pdf -o output.md

The default output is beside the supplied business-case PDF. Layout-aware
extraction preserves heading levels, bold/italic text, inline code, lists,
reading order, and tables. Multiline table cells use HTML <br> tags, supported
by common Markdown renderers. Tables split across PDF pages remain separate
rather than being joined speculatively. Markdown cannot reproduce exact fonts,
page geometry, or merged table cells; use --html-tables for complex tables.
Scanned/image-only pages require a separate OCR step; this script intentionally
uses the original text layer rather than introducing OCR transcription errors.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


DEFAULT_INPUT = (
    Path(__file__).resolve().parent
    / "Data Files"
    / "Business case support email triage.pdf"
)


def extract_pdf_to_md(
    input_path: Path,
    output_path: Path | None = None,
    *,
    omit_footers: bool = False,
    html_tables: bool = False,
) -> Path:
    """Convert all pages, validate the result, and return the output path.

    Explicit relative paths are resolved from the working directory; the default
    input is resolved from this script's directory. Existing output is replaced.
    """
    try:
        import pymupdf
        import pymupdf4llm
    except ImportError as exc:
        raise RuntimeError(
            "Missing PDF dependencies. Install them with "
            "'.venv/bin/python -m pip install -r requirements.txt'."
        ) from exc

    input_path = Path(input_path).expanduser().resolve()
    output_path = (
        Path(output_path).expanduser().resolve()
        if output_path is not None
        else input_path.with_suffix(".md")
    )
    if not input_path.is_file():
        raise FileNotFoundError(f"Input PDF not found: {input_path}")
    if input_path == output_path:
        raise ValueError("Output must not overwrite the input PDF.")

    with pymupdf.open(input_path) as document:
        if not document.is_pdf:
            raise ValueError(f"Input is not a PDF: {input_path}")
        if document.needs_pass:
            raise ValueError("The PDF is password protected; decrypt it first.")
        if document.page_count == 0:
            raise ValueError("The PDF contains no pages.")
        for page in document:
            if not page.get_text().strip():
                raise ValueError(
                    f"Page {page.number + 1} has no extractable text. "
                    "It may be blank or scanned; apply OCR if needed."
                )

        markdown = pymupdf4llm.to_markdown(
            document,
            use_ocr=False,
            header=True,
            footer=not omit_footers,
            render_html_tables=html_tables,
        )

    if not isinstance(markdown, str) or not markdown.strip():
        raise ValueError("PDF extraction produced no Markdown text.")
    # Do not reflow lines or strip inline whitespace: doing so can damage
    # Markdown lists, hard line breaks, and multiline table cells.
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown.rstrip() + "\n", encoding="utf-8")
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("input", nargs="?", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("-o", "--output", type=Path, help="Default: input path with .md suffix")
    parser.add_argument(
        "--omit-footers", action="store_true", help="Omit detected page footers"
    )
    parser.add_argument(
        "--html-tables", action="store_true",
        help="Use HTML tables within Markdown to represent complex table layouts",
    )
    args = parser.parse_args()
    try:
        output = extract_pdf_to_md(
            args.input, args.output,
            omit_footers=args.omit_footers, html_tables=args.html_tables,
        )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(f"Markdown saved to: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
