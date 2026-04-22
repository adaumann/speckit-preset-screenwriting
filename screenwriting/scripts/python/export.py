#!/usr/bin/env python3
"""
Screenplay export script for speckit-preset-screenwriting.
Assembles .fountain files and converts to FDX or PDF.

Usage:
    python export.py --input [assembled.fountain] --format [fountain|fdx|pdf|all]
                     --output [output_dir] --title "[TITLE]"

Requirements:
    - fountain-tools or manual FDX conversion
    - afterwriting CLI (npm install -g afterwriting) for PDF export
"""

import argparse
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="Export screenplay to Fountain, FDX, or PDF.")
    parser.add_argument("--input", required=True, help="Path to assembled .fountain file")
    parser.add_argument("--format", required=True, choices=["fountain", "fdx", "pdf", "all"],
                        help="Output format")
    parser.add_argument("--output", required=True, help="Output directory")
    parser.add_argument("--title", required=True, help="Screenplay title (used for output filename)")
    return parser.parse_args()


def safe_filename(title):
    """Convert title to a safe filename."""
    return re.sub(r"[^a-zA-Z0-9_\-]", "_", title)


def read_fountain(input_path):
    """Read and return the Fountain source text."""
    with open(input_path, "r", encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------------------
# FDX conversion
# ---------------------------------------------------------------------------

class FountainLine:
    SCENE_HEADING = "scene_heading"
    ACTION = "action"
    CHARACTER = "character"
    DIALOGUE = "dialogue"
    PARENTHETICAL = "parenthetical"
    TRANSITION = "transition"
    TITLE_PAGE = "title_page"
    NOTE = "note"
    BLANK = "blank"


def classify_line(line, prev_blank, in_dialogue):
    """Classify a single Fountain line."""
    stripped = line.strip()
    if not stripped:
        return FountainLine.BLANK
    # Title page key-value
    if re.match(r"^(Title|Credit|Author|Source|Draft date|Contact|Notes):", stripped):
        return FountainLine.TITLE_PAGE
    # Scene heading
    if re.match(r"^(INT\.|EXT\.|INT\./EXT\.|I/E\.|EST\.)", stripped, re.IGNORECASE):
        return FountainLine.SCENE_HEADING
    # Forced scene heading
    if stripped.startswith(".") and not stripped.startswith(".."):
        return FountainLine.SCENE_HEADING
    # Transition
    if stripped.endswith("TO:") or stripped in ("CUT TO:", "SMASH CUT TO:", "FADE IN:", "FADE OUT.", "FADE TO:"):
        return FountainLine.TRANSITION
    if stripped.startswith(">") and stripped.endswith("<"):
        return FountainLine.TRANSITION
    # Parenthetical (only valid inside dialogue)
    if in_dialogue and stripped.startswith("(") and stripped.endswith(")"):
        return FountainLine.PARENTHETICAL
    # Character cue: previous line was blank, all caps, optional extensions
    if prev_blank and stripped == stripped.upper() and stripped and not stripped.startswith("//"):
        # Exclude lines that are all-caps transitions
        if not stripped.endswith("TO:"):
            return FountainLine.CHARACTER
    # Dialogue (follows character cue)
    if in_dialogue:
        return FountainLine.DIALOGUE
    return FountainLine.ACTION


def fountain_to_fdx(fountain_text, title):
    """Convert Fountain plain text to Final Draft XML (.fdx)."""
    root = ET.Element("FinalDraft", DocumentType="Script", Template="No", Version="1")
    content = ET.SubElement(root, "Content")

    lines = fountain_text.splitlines()
    prev_blank = True
    in_dialogue = False

    for line in lines:
        kind = classify_line(line, prev_blank, in_dialogue)
        stripped = line.strip()

        if kind == FountainLine.BLANK:
            prev_blank = True
            in_dialogue = False
            continue

        prev_blank = False

        if kind == FountainLine.TITLE_PAGE:
            # Skip title page content — FDX has its own title page mechanism
            continue

        if kind == FountainLine.SCENE_HEADING:
            para = ET.SubElement(content, "Paragraph", Type="Scene Heading")
            ET.SubElement(para, "Text").text = stripped
            in_dialogue = False

        elif kind == FountainLine.ACTION:
            para = ET.SubElement(content, "Paragraph", Type="Action")
            ET.SubElement(para, "Text").text = stripped
            in_dialogue = False

        elif kind == FountainLine.CHARACTER:
            para = ET.SubElement(content, "Paragraph", Type="Character")
            ET.SubElement(para, "Text").text = stripped
            in_dialogue = True

        elif kind == FountainLine.PARENTHETICAL:
            para = ET.SubElement(content, "Paragraph", Type="Parenthetical")
            ET.SubElement(para, "Text").text = stripped

        elif kind == FountainLine.DIALOGUE:
            para = ET.SubElement(content, "Paragraph", Type="Dialogue")
            ET.SubElement(para, "Text").text = stripped

        elif kind == FountainLine.TRANSITION:
            para = ET.SubElement(content, "Paragraph", Type="Transition")
            ET.SubElement(para, "Text").text = stripped
            in_dialogue = False

    # Add basic title page
    title_page = ET.SubElement(root, "TitlePage")
    tp_content = ET.SubElement(title_page, "Content")
    for text, style in [(title, "Title"), ("Written by", "Credit")]:
        para = ET.SubElement(tp_content, "Paragraph")
        para.set("Type", style)
        ET.SubElement(para, "Text").text = text

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    return tree


def write_fdx(tree, output_path):
    """Write FDX XML tree to file with Final Draft header."""
    with open(output_path, "wb") as f:
        f.write(b'<?xml version="1.0" encoding="UTF-8" standalone="no" ?>\n')
        tree.write(f, encoding="utf-8", xml_declaration=False)


# ---------------------------------------------------------------------------
# PDF via Afterwriting CLI
# ---------------------------------------------------------------------------

def export_pdf(fountain_path, pdf_path):
    """Export PDF using the Afterwriting CLI tool."""
    cmd = ["afterwriting", "--source", str(fountain_path), "--pdf", str(pdf_path)]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode != 0:
            print(f"  [ERROR] Afterwriting exited with code {result.returncode}", file=sys.stderr)
            print(f"  {result.stderr.strip()}", file=sys.stderr)
            return False
        return True
    except FileNotFoundError:
        print("  [ERROR] 'afterwriting' CLI not found. Install with: npm install -g afterwriting",
              file=sys.stderr)
        return False
    except subprocess.TimeoutExpired:
        print("  [ERROR] PDF export timed out after 120 seconds.", file=sys.stderr)
        return False


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    args = parse_args()

    input_path = Path(args.input)
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    safe_title = safe_filename(args.title)
    fmt = args.format

    if not input_path.exists():
        print(f"[ERROR] Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    fountain_text = read_fountain(input_path)

    results = {}

    # --- Fountain ---
    if fmt in ("fountain", "all"):
        out = output_dir / f"{safe_title}.fountain"
        out.write_text(fountain_text, encoding="utf-8")
        results["Fountain"] = out
        print(f"  ✓ Fountain → {out}")

    # --- FDX ---
    if fmt in ("fdx", "all"):
        out = output_dir / f"{safe_title}.fdx"
        tree = fountain_to_fdx(fountain_text, args.title)
        write_fdx(tree, out)
        results["FDX"] = out
        print(f"  ✓ FDX      → {out}")

    # --- PDF ---
    if fmt in ("pdf", "all"):
        # Ensure we have a fountain file on disk for afterwriting
        fountain_out = output_dir / f"{safe_title}.fountain"
        if not fountain_out.exists():
            fountain_out.write_text(fountain_text, encoding="utf-8")

        pdf_out = output_dir / f"{safe_title}.pdf"
        ok = export_pdf(fountain_out, pdf_out)
        if ok:
            results["PDF"] = pdf_out
            print(f"  ✓ PDF      → {pdf_out}")
        else:
            print(f"  ✗ PDF export failed (see errors above)", file=sys.stderr)

    print(f"\nExport complete. {len(results)} file(s) written to {output_dir}")


if __name__ == "__main__":
    main()
