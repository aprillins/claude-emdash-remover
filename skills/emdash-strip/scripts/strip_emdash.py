#!/usr/bin/env python3
"""
Strip em dashes from text content.

Rules:
1. " —" after a regular word/character → replaced with ","
2. " —" after a punctuation mark (.?!;: etc.) → dash stripped, kept as " "
3. " —" at the start of a line → dash stripped entirely

Handles em dash (—, U+2014), en dash (–, U+2013), and the ASCII " - " convention.
"""

import re
import sys
import argparse

# Unicode dash characters
EM_DASH = "—"  # —
EN_DASH = "–"  # –

# Punctuation marks that trigger "strip" behavior (not "replace with comma")
# When one of these precedes " —", the dash is removed but the punctuation stays.
PUNCTUATION = r".?!;:,\"\'»\)\]\}%"

# Combined dash regex character class
UNICODE_DASH = rf"[{EM_DASH}{EN_DASH}]"


def strip_emdash(text: str) -> str:
    """
    Process text to strip or replace em dashes according to the rules:

    - "word —"  →  "word,"   (replace with comma)
    - "word—"   →  "word,"   (no-space variant, replace with comma)
    - "? —"     →  "? "      (punctuation: strip dash, keep space)
    - "?—"      →  "? "      (punctuation, no-space variant)
    - "\n—"     →  "\n"      (line-start: strip dash entirely)
    """

    # ── Pass 1: Unicode em/en dashes ──────────────────────────────────

    # 1a. Line-start dash: strip dash and any leading whitespace on that line
    #     "\n   — text" → "\n   text"
    #     "^— text"     → "text" (start of entire string)
    text = re.sub(rf"(^|\n)(\s*){UNICODE_DASH}\s*", r"\1\2", text)

    # 1b. Punctuation + optional space + dash + optional trailing space
    #     → punctuation + space
    #     "? —" → "? ", "! — " → "! ", "?—" → "? "
    text = re.sub(rf"([{PUNCTUATION}])\s*{UNICODE_DASH}\s*", r"\1 ", text)

    # 1c. Regular character + optional space + dash → character + ","
    #     No trailing space consumed: "word — more" → "word, more"
    #     "word —" → "word,", "word—" → "word,"
    text = re.sub(rf"([^\s{PUNCTUATION}])\s*{UNICODE_DASH}", r"\1,", text)

    # ── Pass 2: ASCII " - " convention ────────────────────────────────
    # Many people use " - " (space-hyphen-space) as an em dash substitute.

    # 2a. Line-start " - " → strip
    text = re.sub(r"(^|\n)(\s*)-\s*", r"\1\2", text)

    # 2b. Punctuation + optional space + hyphen + optional trailing space
    #     → punctuation + " "
    #     "? -" → "? ", "! - " → "! "
    text = re.sub(rf"([{PUNCTUATION}])\s*-\s*", r"\1 ", text)

    # 2c. Regular character + optional space + hyphen → character + ","
    #     No trailing space consumed: "word - more" → "word, more"
    #     "word -" → "word,"
    text = re.sub(rf"([^\s{PUNCTUATION}])\s*-", r"\1,", text)

    return text


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Strip em dashes from text content.",
        epilog="""
Examples:
  strip_emdash.py file.txt           Process file, output to stdout
  strip_emdash.py file.txt -i        Modify file in place
  strip_emdash.py file.txt -o out.txt  Write to output file
  cat file.txt | strip_emdash.py     Read from stdin
  echo "hello — world" | strip_emdash.py
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "file",
        nargs="?",
        default=None,
        help="File to process (reads from stdin if omitted)",
    )
    parser.add_argument(
        "-i",
        "--in-place",
        action="store_true",
        help="Modify the input file in place",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Write output to the given file instead of stdout",
    )

    args = parser.parse_args()

    # ── Read input ────────────────────────────────────────────────────
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            print(f"Error: file not found: {args.file}", file=sys.stderr)
            sys.exit(1)
        except OSError as e:
            print(f"Error reading {args.file}: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        if sys.stdin.isatty():
            print(
                "Reading from stdin... (type/paste your text and press Ctrl+D when done)"
            )
        content = sys.stdin.read()

    # ── Process ───────────────────────────────────────────────────────
    result = strip_emdash(content)

    # ── Write output ──────────────────────────────────────────────────
    if args.in_place and args.file:
        with open(args.file, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Processed {args.file} in place.", file=sys.stderr)
    elif args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Wrote output to {args.output}.", file=sys.stderr)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
