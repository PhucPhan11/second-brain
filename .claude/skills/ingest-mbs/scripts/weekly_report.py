"""Fetch the MBS weekly strategy report behind each "Báo cáo Chiến lược thị trường tuần" email.

Usage: python -I -X utf8 weekly_report.py <out_dir> <inbox_dir> --root <repo_root>

For each matching .eml in <inbox_dir> (read-only): email -> MBS web page -> PDF -> text.
Writes to <out_dir>:
  <date>.email.txt   the email body, with link URLs
  <date>.page.txt    the web page's text (its short summary)
  <date>.raw.txt     PDF text in reading order; use this one for prose and table rows
  <date>.layout.txt  PDF text in page layout; only useful for the bar-chart pages
  <date>.json        date, subject, page/PDF URLs, page count
The page and PDF are cached in <repo_root>/inbox/_cache/mbs/<date>/ (gitignored).
Only https links on mbs.com.vn are followed. One status line per email, OK or FAIL;
one failure never stops the run. Exit code 1 if any email failed.
"""
import datetime as dt
import email
import html
import importlib.util
import json
import re
import subprocess
import sys
import unicodedata
from email import policy
from pathlib import Path
from urllib.parse import urljoin, urlparse

SUBJECT = re.compile(r'Báo cáo Chiến lược thị trường tuần\s+(\d{1,2})/(\d{1,2})/(\d{4})', re.I)
sys.dont_write_bytecode = True  # no __pycache__ in the ingest-tcbs skill
TCBS = Path(__file__).resolve().parents[2] / 'ingest-tcbs' / 'scripts'


def load(name):
    """Import a script of the ingest-tcbs skill (python -I leaves its folder off sys.path)."""
    spec = importlib.util.spec_from_file_location(name, TCBS / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


html_to_text = load('extract_eml').html_to_text
pdftotext = load('fetch_pdfs').pdftotext


def allowed(url):
    u = urlparse(url)
    host = (u.hostname or '').lower()
    return u.scheme == 'https' and (host == 'mbs.com.vn' or host.endswith('.mbs.com.vn'))


def fetch(url, dest):
    """Download url to dest unless it is cached. Returns True if it was downloaded."""
    if dest.exists() and dest.stat().st_size > 0:
        return False
    if not allowed(url):
        raise RuntimeError(f'link is not https on mbs.com.vn: {url}')
    tmp = dest.with_suffix(dest.suffix + '.part')
    final = subprocess.run(
        ['curl', '-fsSL', '--proto', '=https', '--proto-redir', '=https', '-A', 'Mozilla/5.0',
         '--max-time', '90', '-o', str(tmp), '-w', '%{url_effective}', url],
        check=True, capture_output=True, text=True).stdout.strip()
    if not allowed(final):
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f'redirected off mbs.com.vn: {final}')
    tmp.replace(dest)
    return True


def find_page(body):
    links = [html.unescape(u) for u in re.findall(r'href="([^"]+)"', body)]
    pages = [u for u in links if allowed(u) and 'chien-luoc' in u]
    if not pages:
        raise RuntimeError('no MBS report link in the email')
    return pages[0]


def find_pdf(page_html, page_url):
    links = [urljoin(page_url, html.unescape(u)) for u in re.findall(r'href="([^"]+\.pdf[^"]*)"', page_html, re.I)]
    pdfs = list(dict.fromkeys(u for u in links if allowed(u)))
    best = [u for u in pdfs if 'chien-luoc' in u.lower()] or pdfs
    if not best:
        raise RuntimeError('no PDF link on the MBS page')
    return best[0]


def process(msg, date, subject, out, root):
    cache = root / 'inbox' / '_cache' / 'mbs' / date
    cache.mkdir(parents=True, exist_ok=True)
    body = msg.get_body(('html', 'plain')).get_content()
    (out / f'{date}.email.txt').write_text(html_to_text(body), encoding='utf-8')

    page_url = find_page(body)
    page, pdf = cache / 'page.html', cache / 'report.pdf'
    fetch(page_url, page)
    page_html = page.read_text(encoding='utf-8', errors='replace')
    (out / f'{date}.page.txt').write_text(html_to_text(page_html), encoding='utf-8')

    pdf_url = find_pdf(page_html, page_url)
    new = fetch(pdf_url, pdf)
    if pdf.read_bytes()[:4] != b'%PDF':
        pdf.unlink()
        raise RuntimeError(f'not a PDF: {pdf_url}')
    raw = pdftotext(pdf, '-raw')
    (out / f'{date}.raw.txt').write_text(raw, encoding='utf-8')
    (out / f'{date}.layout.txt').write_text(pdftotext(pdf, '-layout'), encoding='utf-8')
    pages = raw.count('\f')
    if len(raw) < 200 * max(pages, 1):
        raise RuntimeError(f'PDF has almost no text ({len(raw)} chars, {pages} pages); read {pdf} instead')
    (out / f'{date}.json').write_text(json.dumps(
        {'date': date, 'subject': subject, 'page_url': page_url, 'pdf_url': pdf_url, 'pages': pages},
        ensure_ascii=False, indent=1), encoding='utf-8')
    return f'{pages} pages, {"downloaded" if new else "cached"}, {pdf_url}'


def main():
    a = sys.argv[1:]
    if len(a) != 4 or a[2] != '--root':
        sys.exit(__doc__)
    out, inbox, root = Path(a[0]), Path(a[1]), Path(a[3])
    out.mkdir(parents=True, exist_ok=True)
    emls = sorted(inbox.glob('*.eml'))
    if not emls:
        print('no .eml files found')
    failed = 0
    for p in emls:
        msg = email.message_from_bytes(p.read_bytes(), policy=policy.default)
        subject = unicodedata.normalize('NFC', str(msg['subject'] or ''))
        m = SUBJECT.search(subject)
        if not m:
            failed += 1
            print(f'FAIL {p.name}: not a weekly strategy email (subject {subject!r})')
            continue
        date = dt.date(int(m[3]), int(m[2]), int(m[1])).isoformat()
        try:
            print(f'OK   {date}: {process(msg, date, subject, out, root)}')
        except Exception as e:
            failed += 1
            print(f'FAIL {date}: {e}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
