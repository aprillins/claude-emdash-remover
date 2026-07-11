#!/bin/bash
# PreToolUse hook: strip em/en dashes from Write/Edit content
# Reads hook JSON from stdin, transforms content, outputs hook result
#
# Replacement rules (same as emdash-strip Python skill):
#   1. Line-start dash → strip entirely
#   2. Punctuation + dash → punctuation + space  (dash eliminated)
#   3. Word character + dash → word,            (dash becomes comma)
# Handles em dash (U+2014) and en dash (U+2013).

set -euo pipefail

# Gate: if the skip file exists, pass through unchanged
if [ -f "$HOME/.claude/emdash-skip" ]; then
    input=$(cat)
    echo "$input" | jq -c '{hookSpecificOutput: {hookEventName: "PreToolUse", updatedInput: .tool_input}}'
    exit 0
fi

input=$(cat)

# Determine which field has the text content
field=""
if echo "$input" | jq -e '.tool_input.content' >/dev/null 2>&1; then
    field="content"
elif echo "$input" | jq -e '.tool_input.new_string' >/dev/null 2>&1; then
    field="new_string"
else
    echo '{}'
    exit 0
fi

# Extract content, strip dashes with perl, reconstruct JSON
# \x{2014} = em dash (, ), \x{2013} = en dash (, )
# \x{BB} = », \x{AB} = «  (guillemets, treated as punctuation)
content=$(echo "$input" | jq -r ".tool_input.$field")
cleaned=$(echo "$content" | perl -CS -pe '
  s/^(\s*)[\x{2014}\x{2013}]\s*/$1/g;
  s/([.?!;:,"\x{BB}\x{AB}\)\]\}%])\s*[\x{2014}\x{2013}]\s*/$1 /g;
  s/([^\s.?!;:,"\x{BB}\x{AB}\)\]\}%])\s*[\x{2014}\x{2013}]\s*/$1, /g;
')
echo "$input" | jq -c --arg field "$field" --arg cleaned "$cleaned" '
  .tool_input[$field] = $cleaned |
  {hookSpecificOutput: {hookEventName: "PreToolUse", updatedInput: .tool_input}}
'
