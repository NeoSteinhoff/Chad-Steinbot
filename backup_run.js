const fs = require('fs');
const path = require('path');
const os = require('os');
const { execSync } = require('child_process');

function ensureDir(p){ fs.mkdirSync(p,{recursive:true}); }

const workspaceRoot = path.resolve('/Users/neosteinhoff/.openclaw/workspace');
const backupsRoot = path.resolve(process.cwd(), 'backups');
const today = new Date().toISOString().slice(0,10);
const backupDir = path.join(backupsRoot, today);
ensureDir(backupDir);

// Secrets placeholders mapping
function redactSecrets(text){
  let out = text;
  const patterns = [
    {re: /OPENAI[_-]?API[_-]?KEY|OPENAI_API_KEY