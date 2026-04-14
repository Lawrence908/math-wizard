#!/usr/bin/env python3
"""
ocr_lectures.py -- OCR pipeline for scanned lecture note PDFs.

Converts each PDF in a directory to text, handling both typeset content
(pdftotext) and handwritten annotations (image-based OCR).

Two modes:
  --mode=tesseract  (default) Local OCR via Tesseract. Fast, free. Best for
                    typeset content; degrades on handwriting and math symbols.
  --mode=claude     Cloud OCR via Claude API. Much better on handwriting and
                    mixed math notation. Requires:
                      pip install anthropic
                      export ANTHROPIC_API_KEY=sk-ant-...

Usage:
  # OCR all PDFs in a directory (tesseract mode)
  python ocr_lectures.py subjects/university/discrete/lectures/

  # OCR all PDFs in two directories using Claude
  python ocr_lectures.py --mode=claude \\
      subjects/university/discrete/lectures/ \\
      subjects/university/calculus2/lectures/

  # OCR a single PDF
  python ocr_lectures.py --mode=claude Notes_Section_9_pdf.pdf

  # Set output directory explicitly
  python ocr_lectures.py --output=my_ocr_output/ subjects/university/discrete/lectures/

Output:
  One .md file per PDF written to <output_dir>/ (default: ocr_output/ next to the
  script). Each file contains one section per PDF page, with the page image path
  noted so you can cross-reference.
"""

import argparse
import base64
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def pdf_to_images(pdf_path: Path, out_dir: Path, dpi: int = 200) -> list[Path]:
    """Convert all pages of a PDF to PNG images using pdftoppm."""
    stem = pdf_path.stem.replace(" ", "_")
    prefix = str(out_dir / stem)
    cmd = [
        "pdftoppm",
        "-r", str(dpi),
        "-png",
        str(pdf_path),
        prefix,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  [warn] pdftoppm error: {result.stderr.strip()}", file=sys.stderr)
    images = sorted(out_dir.glob(f"{stem}-*.png"))
    return images


def pdftotext(pdf_path: Path) -> str:
    """Extract embedded (machine-readable) text from a PDF."""
    result = subprocess.run(
        ["pdftotext", "-layout", str(pdf_path), "-"],
        capture_output=True, text=True
    )
    return result.stdout.strip()


def tesseract_ocr(image_path: Path) -> str:
    """Run Tesseract on a single image and return the text."""
    result = subprocess.run(
        ["tesseract", str(image_path), "stdout", "--oem", "1", "--psm", "6",
         "-l", "eng"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"  [warn] tesseract error on {image_path.name}: {result.stderr.strip()}",
              file=sys.stderr)
    return result.stdout.strip()


def claude_ocr(image_path: Path, client, model: str = "claude-haiku-4-5-20251001") -> str:
    """Send one page image to Claude and ask it to transcribe all content."""
    with open(image_path, "rb") as f:
        img_bytes = f.read()
    img_b64 = base64.standard_b64encode(img_bytes).decode()

    prompt = (
        "This is a page of mathematics lecture notes. It contains a mix of "
        "typeset text (the instructor's template) and handwritten annotations "
        "(the student's own notes, proofs, and worked examples). "
        "Please transcribe ALL content on this page faithfully: "
        "typeset text, handwritten text, equations, diagrams described in words, "
        "and any margin notes. "
        "Format equations using LaTeX notation where possible (e.g. $x^2$, \\frac{a}{b}). "
        "Indicate handwritten additions with [HW: ...] so they are distinguishable. "
        "Do not summarise or skip anything -- full verbatim transcription."
    )

    response = client.messages.create(
        model=model,
        max_tokens=4096,
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/png",
                        "data": img_b64,
                    },
                },
                {"type": "text", "text": prompt},
            ],
        }],
    )
    return response.content[0].text.strip()


# ---------------------------------------------------------------------------
# Per-PDF processing
# ---------------------------------------------------------------------------

def process_pdf(pdf_path: Path, out_dir: Path, mode: str, client=None) -> Path:
    """Process one PDF and write a markdown file. Returns the output path."""
    print(f"Processing: {pdf_path.name}")

    out_file = out_dir / (pdf_path.stem.replace(" ", "_") + ".md")

    lines = []
    lines.append(f"# {pdf_path.stem}\n")
    lines.append(f"Source: `{pdf_path}`\n")

    # Always try pdftotext first -- it's instant and gets typeset text perfectly
    embedded = pdftotext(pdf_path)
    if embedded and mode == "tesseract":
        lines.append("\n## Embedded (machine-readable) text\n")
        lines.append("```\n")
        lines.append(embedded)
        lines.append("\n```\n")

    # Convert to images
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        images = pdf_to_images(pdf_path, tmp, dpi=200)

        if not images:
            lines.append("\n[No images extracted -- skipping OCR]\n")
        else:
            lines.append(f"\n## OCR ({mode} mode) -- {len(images)} page(s)\n")
            for i, img in enumerate(images, start=1):
                lines.append(f"\n### Page {i}\n")
                if mode == "claude":
                    text = claude_ocr(img, client)
                else:
                    text = tesseract_ocr(img)
                lines.append(text)
                lines.append("\n")
                print(f"  page {i}/{len(images)} done")

    out_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"  -> {out_file}")
    return out_file


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="OCR scanned lecture PDFs")
    parser.add_argument(
        "paths", nargs="+",
        help="One or more PDF files or directories of PDFs"
    )
    parser.add_argument(
        "--mode", choices=["tesseract", "claude"], default="tesseract",
        help="OCR engine: 'tesseract' (local, free) or 'claude' (API, best quality)"
    )
    parser.add_argument(
        "--output", default="ocr_output",
        help="Output directory for markdown files (default: ocr_output/)"
    )
    parser.add_argument(
        "--dpi", type=int, default=200,
        help="Render DPI for PDF-to-image conversion (default: 200)"
    )
    args = parser.parse_args()

    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Validate mode dependencies
    client = None
    if args.mode == "claude":
        try:
            import anthropic
        except ImportError:
            print("Error: Claude mode requires 'anthropic' package.", file=sys.stderr)
            print("  Install it with: pip install anthropic", file=sys.stderr)
            sys.exit(1)
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            print("Error: set ANTHROPIC_API_KEY environment variable.", file=sys.stderr)
            sys.exit(1)
        client = anthropic.Anthropic(api_key=api_key)

    if args.mode == "tesseract" and not shutil.which("tesseract"):
        print("Error: tesseract not found on PATH.", file=sys.stderr)
        print("  Install it with: sudo apt install tesseract-ocr", file=sys.stderr)
        sys.exit(1)

    if not shutil.which("pdftoppm"):
        print("Error: pdftoppm not found. Install poppler-utils.", file=sys.stderr)
        print("  sudo apt install poppler-utils", file=sys.stderr)
        sys.exit(1)

    # Collect all PDFs
    pdfs: list[Path] = []
    for p in args.paths:
        path = Path(p)
        if path.is_dir():
            pdfs.extend(sorted(path.glob("*.pdf")))
        elif path.suffix.lower() == ".pdf":
            pdfs.append(path)
        else:
            print(f"Warning: skipping non-PDF path: {p}", file=sys.stderr)

    if not pdfs:
        print("No PDF files found.", file=sys.stderr)
        sys.exit(1)

    print(f"Found {len(pdfs)} PDF(s). Mode: {args.mode}. Output: {out_dir}/")
    print()

    for pdf in pdfs:
        try:
            process_pdf(pdf, out_dir, mode=args.mode, client=client)
        except Exception as exc:
            print(f"  [error] {pdf.name}: {exc}", file=sys.stderr)

    print(f"\nDone. {len(pdfs)} file(s) processed -> {out_dir}/")


if __name__ == "__main__":
    main()
