---
name: no-emdash
description: Strip em-dashes from AI-generated content. Use when you want to remove em-dashes (—) from text, or when processing content that contains them.
user-invokable: true
args:
  - name: file
    description: Optional path to a file to strip em-dashes from. If omitted, applies to the current response/selection.
    required: false
---

# No Em-Dash

Strip em-dashes (—) from any content. Em-dashes are the long dash character U+2014.

## Core Rule

**Never use em-dashes (—) in any output.** Replace them with one of:
- A comma + space for parenthetical phrases: "the plan — if approved — will start" → "the plan, if approved, will start"
- A colon for introducing explanations: "one thing mattered — speed" → "one thing mattered: speed"
- A semicolon for joining related clauses: "it was late — the meeting had run long" → "it was late; the meeting had run long"
- A period for complete breaks: "we tried — it failed" → "we tried. It failed."
- A hyphen + spaces for ranges or emphasis (last resort): "pages 10 — 20"

## When Processing a File

If a `file` arg is provided, read the file and output the cleaned version. Offer to write it back.

## When Processing Inline Text

If the user pastes text, return it with all em-dashes replaced using the rules above.

## Edge Cases

- **En-dash (–)**: Leave en-dashes alone unless the user asks otherwise
- **HTML entities**: Also strip `\&mdash;` and `\&#8212;`
- **Code blocks**: Leave em-dashes inside code unchanged (they may be intentional in strings/comments)
- **URLs**: Leave URLs unchanged

## Automated Replacement Pattern

```bash
# Strip em-dashes from text (not code blocks)
sed 's/—/, /g' | sed 's/, , /, /g'
```
