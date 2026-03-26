#!/bin/bash
# Smart backup script - only pushes if there are new changes
# Checks git status and only commits/pushes if there are changes

REPO_DIR="/Users/neosteinhoff/.openclaw/workspace"
SSH_KEY="/Users/neosteinhoff/.openclaw/workspace/.secrets/github_deploy_key"

cd "$REPO_DIR" || exit 1

# Check if there are changes
if git diff-index --quiet HEAD -- 2>/dev/null; then
    echo "📦 No changes to backup"
    exit 0
fi

# There are changes - check what was learned
CHANGES=$(git diff --stat HEAD)
echo "📝 Changes detected: $CHANGES"

# Add all files (respects .gitignore)
git add -A

# Determine what changed for commit message
if echo "$CHANGES" | grep -q "memory/"; then
    COMMIT_MSG="Memory update $(date '+%Y-%m-%d %H:%M')"
elif echo "$CHANGES" | grep -q "research/"; then
    COMMIT_MSG="Research update $(date '+%Y-%m-%d %H:%M')"
elif echo "$CHANGES" | grep -q "scripts/"; then
    COMMIT_MSG="Scripts update $(date '+%Y-%m-%d %H:%M')"
else
    COMMIT_MSG="Daily backup $(date '+%Y-%m-%d %H:%M')"
fi

git commit -m "$COMMIT_MSG"

# Push via SSH
GIT_SSH_COMMAND="ssh -i ${SSH_KEY} -o StrictHostKeyChecking=no" git push origin master

echo "✅ Backed up: $COMMIT_MSG"