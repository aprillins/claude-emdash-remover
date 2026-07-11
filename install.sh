#!/bin/bash
# Install Claude Em-Dash Remover
set -euo pipefail

echo "Installing Claude Em-Dash Remover..."

# 1. Copy hook script
mkdir -p ~/.claude/hooks
cp hooks/strip-emdash.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/strip-emdash.sh
echo "  Hook script installed to ~/.claude/hooks/strip-emdash.sh"

# 2. Copy skills
mkdir -p ~/.claude/skills
cp -r skills/no-emdash ~/.claude/skills/
cp -r skills/emdash-strip ~/.claude/skills/
echo "  Skills installed to ~/.claude/skills/"

# 3. Merge hook into settings.json
SETTINGS="$HOME/.claude/settings.json"

if [ ! -f "$SETTINGS" ]; then
    echo '{"hooks":{"PreToolUse":[]}}' > "$SETTINGS"
fi

# Check if hook already installed
if grep -q "strip-emdash.sh" "$SETTINGS" 2>/dev/null; then
    echo "  Hook already configured in $SETTINGS"
else
    # Merge the snippet into the PreToolUse array
    jq --slurpfile snippet settings-snippet.json \
       '.hooks.PreToolUse += [$snippet[0]]' \
       "$SETTINGS" > "$SETTINGS.tmp" && mv "$SETTINGS.tmp" "$SETTINGS"
    echo "  Hook added to $SETTINGS"
fi

echo ""
echo "Done. Em dashes will now be stripped from all Write and Edit calls."
echo "Restart Claude Code or open /hooks for it to take effect."