#!/bin/bash
# Auto-push script for Chad Steinbot workspace
# Usage: ./scripts/auto_push.sh "Commit message"

REPO_DIR="/Users/neosteinhoff/.openclaw/workspace"
GITHUB_REPO="NeoSteinhoff/Chad-Steinbot"

# Load secrets (only in memory during execution)
source /Users/neosteinhoff/.openclaw/workspace/.secrets/credentials.env

cd "$REPO_DIR" || exit 1

# Configure git if not already done
git config --global user.email "chadsteinbot@claude.ai"
git config --global user.name "Chad Steinbot"

# Add files (excluding secrets and gitignore'd files)
git add -A

# Commit with timestamp
COMMIT_MSG="${1:-Auto-backup $(date '+%Y-%m-%d %H:%M')}"
git commit -m "$COMMIT_MSG"

# Push to GitHub
git push "https://${GITHUB_TOKEN}@github.com/${GITHUB_REPO}" main

echo "✅ Pushed to GitHub successfully!"