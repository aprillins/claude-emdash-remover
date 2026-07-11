---
name: emdash-strip
description: Strip em-dashes from text using a Python program. Rules: " —" after a regular character → ",", and " —" after punctuation → dash stripped. Use when the user wants to programmatically clean em dashes from files or piped text with these specific replacement rules.
user-invocable: true
args:
  - name: input
    description: File path, inline text, or stdin. If omitted, reads from stdin.
    required: false
---

# Em-Dash Strip

Programmatically strip em-dashes from text using a Python script with specific replacement rules.

## Core Rules

1. **Regular character + " —"** → replace with a comma: `"word —"` → `"word,"`
2. **Punctuation + " —"** → strip the dash, keep the space: `"? —"` → `"? "`
3. **Line-start " —"** → strip the dash entirely

Punctuation marks that trigger rule 2: `. ? ! ; : , " ' » ) ] } %`

## How to Use

Run the bundled Python script directly:

```bash
# Process a file, output to stdout
python3 ~/.claude/skills/emdash-strip/scripts/strip_emdash.py file.txt

# Modify a file in place
python3 ~/.claude/skills/emdash-strip/scripts/strip_emdash.py file.txt -i

# Pipe text from stdin
cat file.txt | python3 ~/.claude/skills/emdash-strip/scripts/strip_emdash.py

# Process inline text
echo "hello — world" | python3 ~/.claude/skills/emdash-strip/scripts/strip_emdash.py

# Write to a different output file
python3 ~/.claude/skills/emdash-strip/scripts/strip_emdash.py file.txt -o cleaned.txt
```

## What It Handles

- **Em dash (—, U+2014)** and **en dash (–, U+2013)** as the actual Unicode characters
- **ASCII " - "** convention (space-hyphen-space) that people use when they can't type —
- Multiple dashes in the same text (all occurrences processed)
- Dashes at the start of lines (stripped)
- Dashes next to various punctuation marks

## Edge Cases

- **Code blocks**: The script processes all text equally. If you have code mixed with prose, extract the prose first.
- **En dash (–)**: Treated the same as em dash by default. Edit the script's `EN_DASH` variable if you want different behavior.
- **HTML entities**: The script handles raw Unicode characters. Run `sed 's/&mdash;/—/g; s/&#8212;/—/g'` first to convert HTML entities, then pipe to the script.
