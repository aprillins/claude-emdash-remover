# Claude Em-Dash Remover

Automatically strip em dashes (—) and en dashes (–) from Claude Code output before it lands in your files.

## What It Does

Intercepts every `Write` and `Edit` call Claude Code makes and strips dashes with context-aware rules:

| Rule | Input | Output |
|------|-------|--------|
| Line-start dash | `— text` | `text` |
| Punctuation + dash | `? — text` | `? text` |
| Word + dash | `word — text` | `word, text` |

Punctuation that triggers elimination: `. ? ! ; : , " ' » ) ] } %`

## Install

```bash
git clone git@github.com:aprillins/claude-emdash-remover.git
cd claude-emdash-remover
./install.sh
```

Or manually:

```bash
# 1. Copy the hook script
mkdir -p ~/.claude/hooks
cp hooks/strip-emdash.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/strip-emdash.sh

# 2. Copy the skills
cp -r skills/no-emdash ~/.claude/skills/
cp -r skills/emdash-strip ~/.claude/skills/

# 3. Add the hook to ~/.claude/settings.json
# Merge settings-snippet.json into your existing hooks.PreToolUse array
```

## Bypassing the Hook

To write files that intentionally contain em dashes (like this README):

```bash
touch ~/.claude/emdash-skip    # disable the hook
# ... do your work ...
rm ~/.claude/emdash-skip       # re-enable
```

## How It Works

**Hook** (`hooks/strip-emdash.sh`): A `PreToolUse` hook on `Write|Edit` that runs before file content hits disk. Built with bash + jq + perl — zero dependencies beyond what ships with macOS/Linux.

**Skill** (`skills/no-emdash`): Tells Claude not to use em dashes in the first place. Prompt-level prevention.

**Skill** (`skills/emdash-strip`): CLI tool for manually cleaning em dashes from existing files. Run `python3 strip_emdash.py file.txt -i` to fix files in place.

## Files

```
├── README.md
├── install.sh                  # One-command installer
├── settings-snippet.json       # Hook config to merge into ~/.claude/settings.json
├── hooks/
│   └── strip-emdash.sh         # PreToolUse hook script (bash + jq + perl)
└── skills/
    ├── no-emdash/
    │   └── SKILL.md            # Prompt-level prevention
    └── emdash-strip/
        ├── SKILL.md
        └── scripts/
            └── strip_emdash.py # Python CLI for bulk file cleaning
```
