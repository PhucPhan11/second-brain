"""Post-write checks for a TCBS ingest. Run from anywhere; pass the repo root.

Usage: python -I -X utf8 check.py <repo_root> [--fix]

Checks:
  1. every [[invest/...]] wikilink in changed/new invest/**/*.md resolves to a file
  2. tickers/, themes/, reports/, data/ are append-only (git diff has no removed lines)
  3. invest/data/market-daily.csv: header unchanged, 6 fields per row, dates unique and sorted
  4. inbox/tcbs/ has no .eml left
With --fix:
  - modified tracked files that mix CRLF and LF are normalized to CRLF (core.autocrlf
    checks out CRLF; text appended by tools is LF)
  - new bash.exe.stackdump crash dumps are deleted, tracked ones restored
Exit code 1 if any check fails.
"""
import re
import subprocess
import sys
from pathlib import Path

HEADER = 'date,vnindex,change_pct,liquidity_bn,foreign_net_bn,usd_vnd'


def git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True,
                          encoding='utf-8').stdout


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1]).resolve()
    fix = '--fix' in sys.argv
    problems = []

    status = git(root, 'status', '--porcelain', '-uall', '--', 'invest')
    changed = [l[3:].strip().strip('"') for l in status.splitlines() if l[:2] != ' D']

    # 1. wikilinks
    link = re.compile(r'\[\[([^|\]\\]+?)\\?(?:\||\]\])')
    nlinks = 0
    for f in changed:
        if not f.endswith('.md'):
            continue
        text = re.sub(r'`[^`\n]*`', '', (root / f).read_text(encoding='utf-8'))  # skip inline-code examples
        for target in link.findall(text):
            nlinks += 1
            if not (root / f'{target}.md').exists():
                problems.append(f'broken link in {f}: [[{target}]]')
    print(f'[1] wikilinks: {nlinks} checked in {sum(f.endswith(".md") for f in changed)} files')

    # 2. append-only
    diff = git(root, 'diff', '--', 'invest/tickers', 'invest/themes', 'invest/reports', 'invest/data')
    hunk_lines = [l for l in diff.splitlines()
                  if not l.startswith(('--- a/', '--- /dev/null', '+++ b/', '+++ /dev/null'))]
    removed = [l for l in hunk_lines if l.startswith('-')]
    # line-ending-only changes show as -/+ pairs with identical text; ignore those
    added = {l[1:].rstrip('\r') for l in hunk_lines if l.startswith('+')}
    removed = [l for l in removed if l[1:].rstrip('\r') not in added]
    for l in removed[:10]:
        problems.append(f'removed/edited line in append-only file: {l[:120]}')
    print(f'[2] append-only: {len(removed)} removed lines')

    # 3. CSV
    csv = root / 'invest' / 'data' / 'market-daily.csv'
    rows = [r.rstrip('\r') for r in csv.read_text(encoding='utf-8').splitlines() if r.strip()]
    if rows[0] != HEADER:
        problems.append(f'CSV header changed: {rows[0]}')
    dates = []
    for r in rows[1:]:
        parts = r.split(',')
        if len(parts) != 6:
            problems.append(f'CSV row does not have 6 fields: {r}')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', parts[0]):
            problems.append(f'CSV bad date: {r}')
        dates.append(parts[0])
    if len(set(dates)) != len(dates):
        problems.append('CSV has duplicate dates')
    if dates != sorted(dates):
        problems.append('CSV dates not sorted')
    print(f'[3] CSV: {len(dates)} rows, last {rows[-1]}')

    # 4. inbox
    left = list((root / 'inbox' / 'tcbs').glob('*.eml'))
    if left:
        problems.append(f'{len(left)} .eml still in inbox/tcbs/ (move to inbox/_processed/tcbs/)')
    print(f'[4] inbox/tcbs: {len(left)} .eml left')

    if fix:
        modified = [l[3:].strip().strip('"') for l in git(root, 'status', '--porcelain', '--', 'invest').splitlines()
                    if l[:2] == ' M']
        fixed = 0
        for f in modified:
            p = root / f
            b = p.read_bytes()
            crlf, lf = b.count(b'\r\n'), b.count(b'\n')
            if crlf and crlf != lf:
                p.write_bytes(b.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n'))
                fixed += 1
        tracked = set(git(root, 'ls-files', '--', '*bash.exe.stackdump').split())
        dumps = [p for p in root.rglob('bash.exe.stackdump') if '.git' not in p.parts]
        removed_dumps = restored = 0
        for p in dumps:
            rel = p.relative_to(root).as_posix()
            if rel in tracked:
                if git(root, 'status', '--porcelain', '--', rel).strip():
                    git(root, 'checkout', '--', rel)
                    restored += 1
            else:
                p.unlink()
                removed_dumps += 1
        print(f'[fix] line endings normalized: {fixed}; stackdumps deleted: {removed_dumps}, restored: {restored}')

    if problems:
        print('\nPROBLEMS:')
        for p in problems:
            print(' -', p)
        sys.exit(1)
    print('\nall checks passed')


if __name__ == '__main__':
    main()
