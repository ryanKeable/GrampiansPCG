"""List every link target into Resources/Docs/_archive and decide keep/delete.
Keep = referenced (by file name, or folder path for generic names) from any text file outside the archive
(live docs, records, map, code, memory), or from a kept archive file (transitive). A reference to a folder
keeps its README.md, or every file in it when it has no README."""
import os, re, subprocess, sys, collections
ROOT = 'D:/Unreal/Projects/PGenAusLandscape'
ARC = 'Resources/Docs/_archive/'
MEM = 'C:/Users/minion/.claude/projects/D--Unreal-Projects-PGenAusLandscape/memory'
TEXT = {'.md','.py','.json','.txt','.cjs','.js','.toml','.ps1','.yml','.yaml','.csv','.cpp','.h','.cs','.ini','.jsonl','.html','.svg'}
ls = lambda *a: subprocess.run(['git','-C',ROOT,'ls-files',*a],capture_output=True,text=True,encoding='utf-8').stdout.splitlines()
allf = sorted(set(ls()) | set(ls('--others','--exclude-standard')))
arc = [f for f in allf if f.startswith(ARC)]
roots = [f for f in allf if not f.startswith(ARC) and os.path.splitext(f)[1].lower() in TEXT]
outside_names = collections.Counter(os.path.basename(f) for f in allf if not f.startswith(ARC))
def read(p):
    try:
        if os.path.getsize(p) > 5_000_000: return ''
        return open(p, encoding='utf-8', errors='ignore').read()
    except OSError: return ''
texts = {f: read(f'{ROOT}/{f}') for f in roots}
for n in os.listdir(MEM): texts['memory/' + n] = read(f'{MEM}/{n}')
texts = {k: v for k, v in texts.items() if v}
def key(f):
    b = os.path.basename(f)
    generic = outside_names[b] > 0 or b.lower() in {'readme.md', 'index.md', 'notes.md'}
    return os.path.basename(os.path.dirname(f)) + '/' + b if generic else b
keys = {f: key(f) for f in arc}
folders = sorted({os.path.dirname(f) for f in arc if os.path.dirname(f) + '/' != ARC.rstrip('/') + '/'} - {ARC.rstrip('/')})
GENERIC_DIRS = {'explainers','handoff','kanban','research','visuals'}
folders = [d for d in folders if d != ARC + 'handoff']  # its files are named one by one
fkeys = {d: (d[len(ARC):] if d.split('/')[-1].lower() in GENERIC_DIRS else d.split('/')[-1]) for d in folders}
_rx = {}
def refs_in(text, k):
    r = _rx.get(k) or _rx.setdefault(k, re.compile(r'(?<![\w.-])' + re.escape(k) + r'(?![\w-])'))
    return r.search(text) is not None
kept, why = {}, collections.defaultdict(list)
def keep_folder(d, src):
    members = [f for f in arc if os.path.dirname(f) == d]
    entry = [f for f in members if os.path.basename(f).lower() == 'readme.md']
    top = d.count('/') == ARC.count('/')  # a top-level archive folder: a mention of it keeps only its README
    for f in (entry if (entry or top) else members): why[f].append(src + ' (folder)')
def stem_in(text, stem):
    r = _rx.get('ID:' + stem) or _rx.setdefault('ID:' + stem, re.compile(r'(?<![\w.-])' + re.escape(stem) + r'(?![\w.-])'))
    return r.search(text) is not None
# pass 1: outside roots
for src, t in texts.items():
    for f, k in keys.items():
        if refs_in(t, k): why[f].append(src)
        else:
            stem = os.path.splitext(os.path.basename(f))[0]
            if f.endswith('.md') and len(stem) >= 12 and stem_in(t, stem): why[f].append(src + ' (id)')
    for d, k in fkeys.items():
        if refs_in(t, k): keep_folder(d, src)
out = sys.argv[1]
with open(out, 'w', encoding='utf-8', newline='\n') as o:
    o.write('| Archive file | Verdict | Referenced by (first 3; total) |\n|---|---|---|\n')
    for f in arc:
        r = sorted(set(why[f]))
        o.write(f"| `{f[len(ARC):]}` | {'keep' if r else 'delete'} | {'; '.join('`'+x+'`' for x in r[:3])}{' (' + str(len(r)) + ')' if r else ''} |\n")
dele = [f for f in arc if not why[f]]
open(out + '.delete.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(dele) + '\n')
by = collections.Counter(f[len(ARC):].split('/')[0] for f in arc); kb = collections.Counter(f[len(ARC):].split('/')[0] for f in arc if why[f])
print('roots scanned', len(texts), '| archive files', len(arc), '| keep', len(arc) - len(dele), '| delete', len(dele))
for g in by: print(f'  {g}: {kb[g]} keep of {by[g]}')
