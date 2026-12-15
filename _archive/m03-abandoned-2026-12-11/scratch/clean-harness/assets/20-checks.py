"""Ticket 20's proof as checks that fail when the claim is false (run from the repo root: python -I .scratch/clean-harness/assets/20-checks.py).

1. coverage: every live doc (.md outside _archive/) in the survey's scope falls in exactly one disposition:
   banner (carries a ticket-20 banner), fixed (stale lines rewritten), keep (listed current), or history (a folder kept by rule).
2. stale: no steering doc states a superseded decision, unless the file carries a ticket-20 banner or the line marks itself as history.
3. archive: no file listed in _archive/DELETED.md is named outside the archive (the link script's verdicts, re-read here).
Exit 1 on any failure; prints counts.
"""
import os, re, subprocess, sys

ls = lambda *a: subprocess.run(['git', 'ls-files', *a], capture_output=True, text=True, encoding='utf-8').stdout.splitlines()
files = sorted(set(ls()) | set(ls('--others', '--exclude-standard')))
read = lambda p: open(p, encoding='utf-8', errors='ignore').read()
BANNER = 'clean-harness ticket 20'

SCOPE = ('Resources/Docs/', 'Resources/Schemas/', 'Tools/relief/')
docs = [f for f in files if f.endswith('.md') and f.startswith(SCOPE) and '/_archive/' not in f and '/out/' not in f]
docs += ['Resources/ProjectBrief.md']

FIXED = {'Resources/ProjectBrief.md', 'Resources/Docs/Scope.md', 'Resources/Docs/Plan.md',
         'Resources/Docs/VISUAL-EXPLANATIONS.md', 'Resources/Docs/Explainers/clean-harness-08-at-a-glance.md'}
KEEP = {'Resources/Docs/GLOSSARY.md', 'Resources/Docs/taste.md', 'Resources/Docs/VSCODE-SETUP.md', 'Resources/Docs/Explainers/grampians-formation.md'}
HISTORY = ('Resources/Docs/Research/', 'Resources/Docs/Journal/', 'Resources/Docs/Retro/',
           'Resources/Docs/Handoff/', 'Resources/Docs/Visuals/', 'Resources/Docs/Evidence/', 'Resources/Docs/GrampiansGeology/')

fail = 0
CARD = 'Resources/Docs/Kanban/'
status = lambda f: (re.search(r'^status:\s*"?([\w-]+)', read(f), re.M) or [None, None])[1]
counts = {'banner': 0, 'fixed': 0, 'keep': 0, 'history': 0, 'open card': 0}
unplaced = []
for f in docs:
    head = read(f)[:3000]
    kinds = [k for k, hit in (('banner', BANNER in head), ('fixed', f in FIXED), ('keep', f in KEEP)) if hit]
    if not kinds and f.startswith(CARD):  # cards by status: verified is history, the rest steer work and are scanned
        kinds = ['history' if status(f) == 'verified' else 'open card']
    if not kinds and f.startswith(HISTORY):
        kinds = ['history']
    if len(kinds) != 1 and not (kinds == ['banner', 'fixed']):
        unplaced.append((f, kinds))
    else:
        counts[kinds[0] if kinds != ['banner', 'fixed'] else 'fixed'] += 1
print(f'1 coverage: {len(docs)} live docs; ' + ', '.join(f'{k} {v}' for k, v in counts.items()))
for f, k in unplaced:
    print(f'  FAIL not placed exactly once: {f} {k}'); fail = 1

STALE = [  # superseded decision -> the decision that replaced it
    (r'\b1337\b', 'Seeds are 42/101/202/303 (02 Q4)'),
    (r'Seed 42 only', 'Seed 42 rule deleted (D5)'),
    (r'runs? unattended', 'the author judges claimed passes (13, D7)'),
    (r'Handoff/m03-', 'M03 handoffs moved to _archive/handoff/ (ticket 20)'),
    (r'hook blocks larger images', 'image hook deleted (05, 08)'),
    (r'(?i)\bGITNexus will be used', 'GitNexus removed (08)'),
    (r'top-20 contact sheet', 'calibration loop archived (02, 13)'),
]
MARK = re.compile(r'(?i)supersed|\bhistory\b|earlier note|archived|replaces|revised|~~')  # explicit markers only
steering = [f for f in docs if not f.startswith(HISTORY) and not (f.startswith(CARD) and status(f) == 'verified')]
hits = 0
for f in steering:
    text = read(f)
    if BANNER in text[:3000] and f not in FIXED:
        continue
    for n, line in enumerate(text.splitlines(), 1):
        for pat, why in STALE:
            if re.search(pat, line) and not MARK.search(line):
                print(f'  FAIL stale: {f}:{n}: {why}: {line.strip()[:120]}'); hits += 1; fail = 1
print(f'2 stale: {len(steering)} steering docs scanned, {hits} unmarked stale lines')

# Check 4: no live text names the old path of a card or handoff this ticket moved into _archive/.
# Code (Tools/**, Source/**) is out of scope; CLAUDE.md belongs to ticket 22 (queued rule #4 replaces its l.7).
moved = sorted(n for d in ('Resources/Docs/_archive/kanban', 'Resources/Docs/_archive/handoff') for n in os.listdir(d))
oldpath = re.compile(r'(?:Kanban|Handoff)/(?:' + '|'.join(map(re.escape, moved)) + r')(?![\w-])')
CODE = {'.py', '.cjs', '.js', '.ps1', '.cpp', '.h', '.cs'}
untracked = set(ls('--others', '--exclude-standard'))  # another session's files: reported, not failed, not edited
dead, theirs = [], []
for f in files:
    if '/_archive/' in f or f.startswith('.scratch/') or f == 'CLAUDE.md' or os.path.splitext(f)[1].lower() in CODE or not os.path.isfile(f):
        continue
    if os.path.splitext(f)[1].lower() not in {'.md', '.json', '.txt', '.toml', '.yml', '.yaml', '.html'}:
        continue
    for n, line in enumerate(read(f).splitlines(), 1):
        if oldpath.search(line):
            (theirs if f in untracked else dead).append(f'{f}:{n}')
print(f'4 moved paths: {len(moved)} moved names; {len(dead)} live tracked lines name an old path; {len(theirs)} in untracked files (not ours)')
for d in theirs:
    print(f'  NOTE untracked, left alone: {d}')
for d in dead:
    print(f'  FAIL old path: {d}'); fail = 1

# Check 3 searches the text itself; it does not read the link script's verdicts.
deleted = re.findall(r'^- `(Resources/Docs/[^`]+)`', read('Resources/Docs/_archive/DELETED.md'), re.M)
TEXT = {'.md', '.py', '.json', '.txt', '.cjs', '.js', '.toml', '.ps1', '.yml', '.yaml', '.csv', '.cpp', '.h', '.cs', '.ini', '.jsonl', '.html', '.svg'}
SELF = {'.scratch/clean-harness/assets/20-archive-links.md', '.scratch/clean-harness/assets/20-archive-links.py',
        '.scratch/clean-harness/issues/20-stale-docs-survey.md', '.scratch/clean-harness/assets/20-checks.py'}
MEM = os.path.expanduser('~/.claude/projects/D--Unreal-Projects-PGenAusLandscape/memory')
sources = {f: f for f in files if '/_archive/' not in f and f not in SELF and os.path.splitext(f)[1].lower() in TEXT and os.path.isfile(f)}
if os.path.isdir(MEM):
    sources.update({'memory/' + n: os.path.join(MEM, n) for n in os.listdir(MEM)})
corpus = {k: read(p) for k, p in sources.items() if os.path.getsize(p) < 5_000_000}
corpus = {k: v + '\n' + ' '.join(a + x.strip() + c for a, b, c in re.findall(r'([\w./-]*)\{([^{}\n]+)\}([\w./-]*)', v) for x in b.split(','))
          for k, v in corpus.items()}  # brace lists: a--{x,y}.md -> a--x.md a--y.md
tails = {m for v in corpus.values() for m in re.findall(r'(?:…|\.\.\.)([\w.-]{8,})', v)}  # names shortened with an ellipsis
named = []
for d in deleted:
    base = os.path.basename(d); stem = os.path.splitext(base)[0]
    keys = {base, stem} | ({stem.split('--', 1)[1]} if '--' in stem else set())
    pats = [re.compile(r'(?<![\w.])-*' + re.escape(k) + r'(?![\w-])(?!\.\w)') for k in keys if len(k) >= 8]
    pats.append(re.compile(r'(?<![\w.-])' + re.escape(base) + r'(?![\w-])'))
    hits = [k for k, v in corpus.items() if any(p.search(v) for p in pats)]
    hits += ['(shortened) ' + t for t in tails if base.endswith(t)]
    if hits:
        named.append((d, hits[:3]))
present = [d for d in deleted if os.path.exists(d)]
print(f'3 archive: {len(deleted)} deleted; searched {len(corpus)} text files outside _archive/; {len(named)} still named; {len(present)} still on disk')
for d, h in named:
    print(f'  FAIL named: {d} <- {h}')
if named or present:
    fail = 1
sys.exit(fail)
