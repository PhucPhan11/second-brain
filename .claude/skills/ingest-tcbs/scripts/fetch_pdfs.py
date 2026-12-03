"""Download the PDFs referenced by extract_eml.py JSON files and convert them to UTF-8 text.

Usage:
  python -I -X utf8 fetch_pdfs.py <repo_root> <json-or-dir> [...]      download + convert
  python -I -X utf8 fetch_pdfs.py <repo_root> --count-only <json-or-dir> [...]
  python -I -X utf8 fetch_pdfs.py --raw <pdf> <page>                    one page, -raw mode

Fetched per email: every analysis report (R_<code>.pdf) and the 1-click of each
recommended ticker (1C_<TICKER>.pdf). Other 1-clicks are not fetched.
Files go to <repo_root>/inbox/_cache/tcbs/<date>/ (gitignored). For each PDF it writes
<name>.txt (pdftotext -enc UTF-8 -layout, pages separated by form feeds) and
<name>.p1.txt (page 1 only, whitespace collapsed) - page 1 of a TCBS report is its summary.
Already-cached files are skipped; one failure never stops the run.
"""
import json
import re
import subprocess
import sys
from pathlib import Path


def targets(json_paths):
    for jp in json_paths:
        d = json.loads(Path(jp).read_text(encoding='utf-8'))
        for r in d['reports']:
            yield d['date'], f"R_{r['code']}", r['url']
        for r in d['recommendations']:
            yield d['date'], f"1C_{r['ticker']}", r['oneclick_url']


def collapse(text):
    lines = [re.sub(r'[ \t]{2,}', '  ', l).rstrip() for l in text.splitlines()]
    return '\n'.join(l for l in lines if l.strip())


def pdftotext(pdf, *args):
    return subprocess.run(['pdftotext', '-enc', 'UTF-8', *args, str(pdf), '-'],
                          capture_output=True, check=True).stdout.decode('utf-8', 'replace')


def expand(args):
    out = []
    for a in args:
        p = Path(a)
        out += sorted(p.glob('*.json')) if p.is_dir() else [p]
    return out


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == '--raw':
        print(pdftotext(a[1], '-raw', '-f', a[2], '-l', a[2]))
        return
    root, rest = Path(a[0]), a[1:]
    count_only = '--count-only' in rest
    jsons = expand([x for x in rest if x != '--count-only'])
    items = list(targets(jsons))
    cache = root / 'inbox' / '_cache' / 'tcbs'
    todo = [(d, n, u) for d, n, u in items if not (cache / d / f'{n}.txt').exists()]
    if count_only:
        print(f'{len(items)} PDFs referenced, {len(todo)} not cached yet')
        return
    ok = fail = skip = 0
    for date, name, url in items:
        folder = cache / date
        folder.mkdir(parents=True, exist_ok=True)
        pdf, txt, p1 = folder / f'{name}.pdf', folder / f'{name}.txt', folder / f'{name}.p1.txt'
        try:
            if txt.exists() and txt.stat().st_size > 0:
                skip += 1
                status = 'cached'
            else:
                subprocess.run(['curl', '-sSL', '-A', 'Mozilla/5.0', '--max-time', '90', '-o', str(pdf), url],
                               check=True, capture_output=True)
                if pdf.read_bytes()[:4] != b'%PDF':
                    raise RuntimeError('not a PDF (page missing or blocked)')
                txt.write_text(pdftotext(pdf, '-layout'), encoding='utf-8')
                ok += 1
                status = 'ok'
            if not p1.exists():
                p1.write_text(collapse(pdftotext(pdf, '-layout', '-f', '1', '-l', '1')), encoding='utf-8')
            print(f'{status:6} {date}/{name}  ({p1.stat().st_size} B page 1)')
        except Exception as e:
            fail += 1
            print(f'FAIL   {date}/{name}  {url}  -> {e}')
    print(f'done: {ok} downloaded, {skip} cached, {fail} failed')


if __name__ == '__main__':
    main()
