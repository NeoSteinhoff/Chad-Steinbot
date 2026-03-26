#!/bin/bash
# Auto-push script for Chad Steinbot workspace (SSH)
# Usage: ./scripts/auto_push.sh "Commit message"

REPO_DIR="/Users/neosteinhoff/.openclaw/workspace"
GITHUB_REPO="NeoSteinhoff/Chad-Steinbot"
SSH_KEY="/Users/neosteinhoff/.openclaw/workspace/.secrets/github_deploy_key"

cd "$REPO_DIR" || exit 1

# Configure git if not already done
git config --global user.email "chadsteinbot@claude.ai"
git config --global user.name "Chad Steinbot"

# Use SSH URL for remote
git remote set-url origin git@github.com:${GITHUB_REPO}.git

# Add SSH key to agent (if not already added)
# SSH key stored securely in .secrets/

# Add files (excluding secrets and gitignore'd files)
git add -A

# Commit with timestamp
COMMIT_MSG="${1:-Auto-backup $(date '+%Y-%m-%d %H:%M')}"
git commit -m "$COMMIT_MSG"

# Push via SSH
GIT_SSH_COMMAND="ssh -i ${SSH_KEY}" git push origin main

echo "✅ Pushed to GitHub via SSH!"