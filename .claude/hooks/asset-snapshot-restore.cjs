#!/usr/bin/env node
// Usage: node asset-snapshot-restore.cjs [timestamp|latest] [projectRoot]   (root defaults to $CLAUDE_PROJECT_DIR, else cwd)
// Copies every file in Backup/snapshots/<id>/ back over the live project (paths are project-relative).
const fs = require('fs'), path = require('path');
const root = path.resolve(process.argv[3] || process.env.CLAUDE_PROJECT_DIR || process.cwd());
const base = path.join(root, 'Backup', 'snapshots');
const ids = fs.existsSync(base) ? fs.readdirSync(base).sort() : [];
const arg = process.argv[2] || 'latest';
const id = arg === 'latest' ? ids[ids.length - 1] : ids.find(i => i === arg);
if (!id) { console.error(`no snapshot "${arg}" in ${base}; have: ${ids.join(', ') || '(none)'}`); process.exit(1); }
let n = 0;
(function copy(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { copy(p); continue; }
    const to = path.join(root, path.relative(path.join(base, id), p));
    fs.mkdirSync(path.dirname(to), { recursive: true });
    fs.copyFileSync(p, to); n++;
  }
})(path.join(base, id));
console.log(`restored ${n} file(s) from ${id}`);
