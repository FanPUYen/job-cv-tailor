#!/usr/bin/env python3
"""Extract CV text from common file formats.

Supported directly:
- .txt, .md, .tex
- .docx via the Python standard library
- .pdf via pypdf, pdfplumber, or the pdftotext command when available

Usage:
    python extract_cv_text.py path/to/cv.pdf
    python extract_cv_text.py path/to/cv.docx --output cv.txt
"""

from __future__ import annotations

import argparse
import html
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree


TEXT_EXTENSIONS = {".txt", ".md", ".markdown", ".tex", ".rst"}


def read_text_file(path: Path) -> str:
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(errors="replace")


def extract_docx(path: Path) -> str:
    parts: list[str] = []
    namespace = {
        "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    }

    with zipfile.ZipFile(path) as archive:
        names = ["word/document.xml"]
        names.extend(
            name
            for name in archive.namelist()
            if name.startswith("word/header") or name.startswith("word/footer")
        )

        for name in names:
            if name not in archive.namelist():
                continue
            root = ElementTree.fromstring(archive.read(name))
            for paragraph in root.findall(".//w:p", namespace):
                texts = [
                    node.text or ""
                    for node in paragraph.findall(".//w:t", namespace)
                ]
                line = "".join(texts).strip()
                if line:
                    parts.append(line)

    return "\n".join(parts)


def extract_pdf_with_pypdf(path: Path) -> str | None:
    try:
        from pypdf import PdfReader  # type: ignore
    except Exception:
        return None

    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    text = "\n\n".join(pages).strip()
    return text or None


def extract_pdf_with_pdfplumber(path: Path) -> str | None:
    try:
        import pdfplumber  # type: ignore
    except Exception:
        return None

    pages = []
    with pdfplumber.open(str(path)) as pdf:
        for page in pdf.pages:
            pages.append(page.extract_text() or "")
    text = "\n\n".join(pages).strip()
    return text or None


def extract_pdf_with_pdftotext(path: Path) -> str | None:
    try:
        result = subprocess.run(
            ["pdftotext", "-layout", str(path), "-"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except (FileNotFoundError, subprocess.CalledProcessError):
        return None
    text = result.stdout.strip()
    return text or None


def extract_pdf(path: Path) -> str:
    for extractor in (
        extract_pdf_with_pypdf,
        extract_pdf_with_pdfplumber,
        extract_pdf_with_pdftotext,
    ):
        text = extractor(path)
        if text:
            return text
    raise RuntimeError(
        "Could not extract PDF text. Install pypdf/pdfplumber or pdftotext, "
        "or provide the CV as DOCX/TXT/Markdown."
    )


def clean_text(text: str) -> str:
    text = html.unescape(text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text.strip() + "\n"


def extract(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in TEXT_EXTENSIONS:
        return read_text_file(path)
    if suffix == ".docx":
        return extract_docx(path)
    if suffix == ".pdf":
        return extract_pdf(path)
    raise ValueError(f"Unsupported file type: {suffix or '<none>'}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract text from a CV file.")
    parser.add_argument("input", type=Path, help="CV file to read")
    parser.add_argument("--output", "-o", type=Path, help="Optional text output path")
    args = parser.parse_args()

    if not args.input.exists():
        parser.error(f"Input file does not exist: {args.input}")

    text = clean_text(extract(args.input))

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
