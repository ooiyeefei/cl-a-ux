#!/bin/bash
#
# CL-a-ux Setup Script
# Adds cl-a-ux command to your shell
#
# Run this once: source setup_alias.sh
#

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Add to current session
alias lux-claude="$SCRIPT_DIR/lux-claude"

echo "Alias added to current session!"
echo ""
echo "To make it permanent, add this to your ~/.zshrc or ~/.bashrc:"
echo ""
echo "  alias lux-claude='$SCRIPT_DIR/lux-claude'"
echo ""
echo "Usage:"
echo "  lux-claude <project_path> \"<prompt>\""
echo ""
echo "Examples:"
echo "  # Excalidraw diagram"
echo "  lux-claude ~/code/my-app \"Create an excalidraw diagram with skill ccc-skills excalidraw\""
echo ""
echo "  # Streak challenges"
echo "  lux-claude ~/code/my-app \"/streak-new\""
echo "  lux-claude ~/code/my-app \"/streak\""
echo "  lux-claude ~/code/my-app \"/streak-stats\""
echo ""
echo "  # Code tasks"
echo "  lux-claude ~/code/my-app \"Review this codebase\""
echo "  lux-claude ~/code/my-app \"Write unit tests\""
echo ""
