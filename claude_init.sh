#!/usr/bin/env bash
set -Eeuo pipefail

# Claude Code template initialization script
# Copies .claude/, CLAUDE.md, and .gitignore to a target project directory

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${1:-}"

usage() {
  echo "Usage: $0 <target-directory>"
  echo ""
  echo "Example:"
  echo "  $0 /path/to/my-project"
  echo ""
  echo "Copies Claude Code configuration to target directory:"
  echo "  - .claude/ (snippets, hooks, settings.json)"
  echo "  - CLAUDE.md"
  echo "  - .gitignore (if not present in target)"
  exit 1
}

# Check if target directory argument provided
if [[ -z "$TARGET_DIR" ]]; then
  echo "Error: No target directory specified"
  usage
fi

# Resolve absolute path
TARGET_DIR="$(realpath "$TARGET_DIR" 2>/dev/null || echo "$TARGET_DIR")"

# Check if target exists and is a directory
if [[ ! -d "$TARGET_DIR" ]]; then
  echo "Error: Target directory does not exist: $TARGET_DIR"
  exit 1
fi

# Check if target is writable
if [[ ! -w "$TARGET_DIR" ]]; then
  echo "Error: Target directory is not writable: $TARGET_DIR"
  exit 1
fi

echo "Initializing Claude Code configuration in: $TARGET_DIR"
echo ""

# Copy .claude directory
if [[ -d "$SCRIPT_DIR/.claude" ]]; then
  echo "Copying .claude/ ..."
  cp -r "$SCRIPT_DIR/.claude" "$TARGET_DIR/"
  echo "✓ .claude/ copied"
else
  echo "Error: .claude/ not found in template repository"
  exit 1
fi

# Copy CLAUDE.md
if [[ -f "$SCRIPT_DIR/CLAUDE.md" ]]; then
  echo "Copying CLAUDE.md ..."
  cp "$SCRIPT_DIR/CLAUDE.md" "$TARGET_DIR/"
  echo "✓ CLAUDE.md copied"
else
  echo "Warning: CLAUDE.md not found in template repository"
fi

# Copy .gitignore only if not present in target
if [[ ! -f "$TARGET_DIR/.gitignore" ]] && [[ -f "$SCRIPT_DIR/.gitignore" ]]; then
  echo "Copying .gitignore ..."
  cp "$SCRIPT_DIR/.gitignore" "$TARGET_DIR/"
  echo "✓ .gitignore copied"
elif [[ -f "$TARGET_DIR/.gitignore" ]]; then
  echo "⊘ .gitignore already exists in target (skipped)"
fi

# Make hooks executable
if [[ -d "$TARGET_DIR/.claude/hooks" ]]; then
  echo "Setting hook permissions ..."
  chmod +x "$TARGET_DIR/.claude/hooks"/*.py 2>/dev/null || true
  echo "✓ Hooks are executable"
fi

echo ""
echo "✓ Claude Code configuration initialized successfully!"
echo ""
echo "Next steps:"
echo "  1. cd $TARGET_DIR"
echo "  2. Edit .claude/snippets/00-core-style.md (language, role)"
echo "  3. Add project-specific notes to .claude/snippets/90-project-notes.md"
echo "  4. Adjust .claude/settings.json permissions as needed"