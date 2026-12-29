"""Fetch the report behind each MBS Research email (weekly strategy, sector, stock, warrants...).

Usage: python -I -X utf8 mbs_report.py <out_dir> <inbox_dir> --root <repo_root>

For each .eml in <inbox_dir> (read-only): email -> MBS web page -> PDF -> text.
<name> is <date>_<slug>, where <date> is the publish date on the web page. Writes to <out_dir>:
  <name>.email.txt   the email body, with link URLs
  <name>.page.txt    the web page's summary; it can differ from the email
  <name>.raw.txt     PDF text in reading order; use this one for prose and table rows
  <name>.layout.txt  PDF text in page layout; only useful for charts and wide tables
  <name>.json        date (and where it came from), kind, subject, page/PDF URLs, page count
Pages and PDFs are cached in <repo_root>/inbox/_cache/mbs/ (gitignored).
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
from concurrent.futures import ThreadPoolExecutor
from email import policy
from email.utils import parseaddr
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

DATE = r'(\d{1,2})/(\d{1,2})/(\d{4})'
WORKERS = 4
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


def nfc(s):
    return unicodedata.normalize('NFC', s)


def mbs_host(host):
    host = (host or '').lower()
    return host == 'mbs.com.vn' or host.endswith('.mbs.com.vn')


def allowed(url):
    u = urlparse(url)
    return u.scheme == 'https' and mbs_host(u.hostname)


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
    pages = [u for u in links if allowed(u) and urlparse(u).path.strip('/')]
    if not pages:
        raise RuntimeError('no MBS report link in the email')
    return pages[0]


def find_pdf(page_html, page_url):
    links = [urljoin(page_url, html.unescape(u)) for u in re.findall(r'href="([^"]+\.pdf[^"]*)"', page_html, re.I)]
    pdfs = list(dict.fromkeys(u for u in links if allowed(u)))
    if not pdfs:
        raise RuntimeError('no PDF link on the MBS page')
    return pdfs[0], len(pdfs)


def slugify(url):
    s = unicodedata.normalize('NFKD', unquote(urlparse(url).path.strip('/').split('/')[-1]))
    return re.sub(r'[^a-z0-9]+', '-', s.encode('ascii', 'ignore').decode().lower()).strip('-')[:80]


def kind_of(subject):
    low = subject.lower()
    if 'chứng quyền' in low:
        return 'warrant'
    if 'chiến lược thị trường tuần' in low:
        return 'weekly'
    if 'chiến lược' in low:
        return 'strategy'
    if low.startswith('ngành'):
        return 'sector'
    return 'stock' if re.match(r'[A-Z][A-Z0-9]{2}\s*[–-]', subject) else 'other'


def report_date(page_text, subject, sent):
    for text, pattern, origin in ((page_text, r'Ngày đăng:?\s*' + DATE, 'page'),
                                  (subject, r'tuần\s+' + DATE, 'subject')):
        m = re.search(pattern, text, re.I)
        if m:
            return dt.date(int(m[3]), int(m[2]), int(m[1])).isoformat(), origin
    if not sent:
        raise RuntimeError('no date on the page, in the subject or in the email header')
    return sent.date().isoformat(), 'SEND DATE'


def process(path, out, cache):
    msg = email.message_from_bytes(path.read_bytes(), policy=policy.default)
    subject = nfc(str(msg['subject'] or ''))
    sender = parseaddr(str(msg['from'] or ''))[1]
    if not mbs_host(sender.rpartition('@')[2]):
        raise RuntimeError(f'not sent by MBS ({sender or "no sender"})')
    body = msg.get_body(('html', 'plain')).get_content()

    page_url = find_page(body)
    slug = slugify(page_url)
    page = cache / f'{slug}.html'
    fetch(page_url, page)
    page_html = page.read_text(encoding='utf-8', errors='replace')
    page_text = nfc(html_to_text(page_html))
    date, origin = report_date(page_text, subject, msg['date'].datetime if msg['date'] else None)
    name = f'{date}_{slug}'

    pdf_url, npdf = find_pdf(page_html, page_url)
    pdf = cache / f'{name}.pdf'
    new = fetch(pdf_url, pdf)
    if pdf.read_bytes()[:4] != b'%PDF':
        pdf.unlink()
        raise RuntimeError(f'not a PDF: {pdf_url}')
    raw = nfc(pdftotext(pdf, '-raw'))
    pages = raw.split('\f')[:-1]

    start, end = page_text.find('Ngày đăng'), page_text.find('Báo cáo liên quan')
    summary = page_text[max(start, 0):end if end > 0 else None]
    for ext, text in (('email', nfc(html_to_text(body))), ('page', summary), ('raw', raw),
                      ('layout', nfc(pdftotext(pdf, '-layout')))):
        (out / f'{name}.{ext}.txt').write_text(text, encoding='utf-8')
    kind = kind_of(subject)
    (out / f'{name}.json').write_text(json.dumps(
        {'date': date, 'date_from': origin, 'kind': kind, 'subject': subject, 'page_url': page_url,
         'pdf_url': pdf_url, 'pages': len(pages), 'source_eml': path.name}, ensure_ascii=False, indent=1),
        encoding='utf-8')

    notes = []
    thin = [str(i) for i, t in enumerate(pages, 1) if len(t.strip()) < 100]
    if thin:
        notes.append(f'LITTLE TEXT on page(s) {",".join(thin)}: view them in {pdf.as_posix()}')
    if npdf > 1:
        notes.append(f'{npdf} PDFs on the page, used the first')
    return (f'{name} [{kind}] date from {origin}, {len(pages)} pages, {len(raw)} chars, '
            f'{"downloaded" if new else "cached"}' + ''.join(f'\n       {n}' for n in notes))


def main():
    a = sys.argv[1:]
    if len(a) != 4 or a[2] != '--root':
        sys.exit(__doc__)
    out, inbox, cache = Path(a[0]), Path(a[1]), Path(a[3]) / 'inbox' / '_cache' / 'mbs'
    out.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)
    emls = sorted(inbox.glob('*.eml'))
    if not emls:
        print('no .eml files found')
    failed = 0
    with ThreadPoolExecutor(WORKERS) as pool:
        jobs = [(p, pool.submit(process, p, out, cache)) for p in emls]
        for p, job in jobs:
            try:
                print('OK  ', job.result())
            except Exception as e:
                failed += 1
                print(f'FAIL {p.name}: {e}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
