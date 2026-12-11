"""OCR MBS morning-brief images into one compact, checked JSON per brief.

Usage:
  python -I -X utf8 ocr_mbs.py <out_dir> <inbox_dir> [--root <repo_root>]
  python -I -X utf8 ocr_mbs.py <out_dir> --from-text <file.txt> [--root <repo_root>]   (parser test, no OCR)

For each brief ("TỔNG HỢP THÔNG TIN SÁNG NGÀY DD/MM/YYYY") it writes:
  <out_dir>/<date>/<image>.txt   raw OCR text per image
  <out_dir>/<date>.json          parsed fields, news items, tickers, themes, checks
and prints one summary line. Numbers are kept as canonical strings ("-72.80":
dot decimal, no thousands separator) so the writer keeps the printed decimals.

Exit codes: 0 ok, 1 nothing found, 2 TESSERACT_MISSING.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from datetime import date
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
TESSDATA = SKILL / 'tessdata'
ALIASES = json.loads((SKILL / 'references' / 'aliases.json').read_text(encoding='utf-8'))
IMG_EXT = {'.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tif', '.tiff'}
WEEKDAY = {1: 'Thứ Hai', 2: 'Thứ Ba', 3: 'Thứ Tư', 4: 'Thứ Năm', 5: 'Thứ Sáu', 6: 'Thứ Bảy', 7: 'Chủ Nhật'}


# ---------------------------------------------------------------- text utils
def plain(s):
    """Lowercase, accents removed (đ -> d): for keyword matching only."""
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()


NUM = r'[+\-−–]?\s?\d[\d.,]*\d|[+\-−–]?\s?\d'


def canon(tok):
    """'1,671.98' / '59.354,99' / '-657,34' / '763,754' -> canonical string."""
    tok = tok.replace(' ', '').replace('−', '-').replace('–', '-')
    sign = '-' if tok.startswith('-') else ''
    tok = tok.lstrip('+-')
    seps = [c for c in tok if c in '.,']
    if not seps:
        return sign + tok
    last = max(tok.rfind('.'), tok.rfind(','))
    head, tail = tok[:last], tok[last + 1:]
    if len(set(seps)) == 1 and len(seps) > 1 and len(tail) == 3:
        # 1,234,567 or 1.234.567: all thousands separators
        return sign + tok.replace(seps[0], '')
    head = head.replace('.', '').replace(',', '')
    return f'{sign}{head}.{tail}'


def nums(s):
    return [canon(m.group()) for m in re.finditer(NUM, s)]


def f(x):
    return float(x) if x not in (None, '') else None


def signed(v, text):
    """Apply Tăng/Giảm wording when the number has no sign."""
    if v is None or v.startswith('-'):
        return v
    p = plain(text)
    if re.search(r'\bgiam\b', p) and not re.search(r'\btang\b', p):
        return '-' + v
    return v


# ---------------------------------------------------------------- OCR
def find_tesseract():
    for c in (os.environ.get('TESSERACT'), shutil.which('tesseract'),
              r'C:\Program Files\Tesseract-OCR\tesseract.exe',
              os.path.expandvars(r'%LOCALAPPDATA%\Programs\Tesseract-OCR\tesseract.exe')):
        if c and Path(c).is_file():
            return c
    return None


# Two passes at different upscales (grayscale, vie+eng, psm 6). Tuned on the 10/12/2026
# brief: each pass alone misreads a digit or two, rarely the same one, so any number the
# passes disagree on is flagged for the agent to check against the image.
SCALES = (4, 5)


def ocr(tess, img, scale=4):
    src = img
    tmp = None
    try:
        from PIL import Image
        im = Image.open(img).convert('L')
        im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
        tmp = tempfile.NamedTemporaryFile(suffix='.png', delete=False)
        tmp.close()
        im.save(tmp.name)
        src = tmp.name
    except ImportError:
        pass
    try:
        args = [tess, str(src), 'stdout', '-l', 'vie+eng', '--psm', '6']
        if (TESSDATA / 'vie.traineddata').exists() and (TESSDATA / 'eng.traineddata').exists():
            args += ['--tessdata-dir', str(TESSDATA)]
        r = subprocess.run(args, capture_output=True)
        if r.returncode:
            sys.exit(f'tesseract failed on {img}: {r.stderr.decode("utf-8", "replace")[:300]}')
        return r.stdout.decode('utf-8', 'replace')
    finally:
        if tmp:
            os.unlink(tmp.name)


# ---------------------------------------------------------------- parsing
SECTIONS = [('cac chi so', None), ('chi so quoc', 'intl_idx'), ('chi so trong', 'vn_idx'),
            ('tin quoc', 'intl'), ('tin trong', 'domestic'), ('tin doanh', 'corp')]
INTL = [('dxy', 'DXY'), ('xau', 'XAU'), ('vang', 'XAU'), ('nikkei', 'Nikkei 225'),
        ('ftse', 'FTSE China 50'), ('nasdaq', 'Nasdaq'), ('wt', 'WTI'), ('dau', 'WTI')]


def title_date(text):
    m = re.search(r'NG[AÀ]Y\s*(\d{1,2})\s*[/.\-]\s*(\d{1,2})\s*[/.\-]\s*(\d{4})', text, re.I)
    if not m:
        m = re.search(r'sang\s*ngay\s*(\d{1,2})\s*[/.\-]\s*(\d{1,2})\s*[/.\-]\s*(\d{4})', plain(text))
    return date(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None


def split_sections(texts):
    """Return {section: [lines]}; header lines (broker name, sources) dropped."""
    out = {}
    for text in texts:
        cur = None
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            p = plain(line)
            hit = next((key for kw, key in SECTIONS if kw in p and len(p) < len(kw) + 16), 'none')
            if hit != 'none':
                cur = hit
                continue
            if cur is None or 'nguon:' in p or 'mbs: id' in p or 'mbs id' in p:
                continue
            out.setdefault(cur, []).append(line)
    return out


def items(lines):
    """Merge numbered items (1. / 1) / 10.) with their continuation lines."""
    res = []
    for line in lines:
        m = re.match(r'^\s*[\*\-•]?\s*(\d{1,2})\s*[.)]\s*(.*)', line) \
            or re.match(r'^\s*(\d{1,2})\s+([A-ZÀ-ỸĐ].*)', line) \
            or re.match(r'^\s*(\S{1,2})\s*\.\s+([A-ZÀ-ỸĐ\'"“‘].*)', line)
        if m:
            res.append(m.group(2).strip())
        elif line.lstrip().startswith(('=>', '⇒', '->')) and res:
            res[-1] += ' ' + line.strip()
        elif res:
            res[-1] += ' ' + line.strip()
    return [re.sub(r'\s+', ' ', r).strip(' ;') for r in res]


def after_colon(s):
    return s.split(':', 1)[1] if ':' in s else s


def parse_intl_idx(lines):
    out = {}
    for it in items(lines):
        p = plain(it)
        key = next((k for kw, k in INTL if kw in p), None)
        if not key or key in out:
            continue
        body = after_colon(it)
        pct = re.search(r'\(\s*(' + NUM + r')\s*%\s*\)', body)
        body_np = body[:pct.start()] if pct else body
        ns = nums(body_np)
        rec = {'value': ns[-1] if ns else None, 'change': ns[0] if len(ns) >= 2 else None,
               'pct': canon(pct.group(1)) if pct else None}
        if rec['change'] and rec['pct'] and float(rec['pct']) != 0 \
                and (rec['change'].startswith('-') != rec['pct'].startswith('-')):
            # a dropped minus is a common OCR slip; the % in brackets carries the sign
            rec['change'] = ('-' if rec['pct'].startswith('-') else '') + rec['change'].lstrip('+-')
        out[key] = rec
    return out


def parse_vn(lines):
    vn, foreign, prop = {}, {}, {}
    block = None
    for line in lines:
        p = plain(line)
        body = after_colon(line)
        if 'vnindex' in p and ('diem' in p or 'dat' in p) and 'khoi ngoai' not in p and 'tu doanh' not in p:
            pct = re.search(r'\(\s*(' + NUM + r')\s*%\s*\)', body)
            ns = nums(body[:pct.start()] if pct else body)
            if len(ns) >= 2:
                vn['change'] = signed(ns[0], body)
                vn['close'] = ns[1]
            if pct:
                vn['pct'] = signed(canon(pct.group(1)), body)
        elif 'khoi luong' in p or 'gia tri gd' in p:
            m = re.search(r'(' + NUM + r')\s*tri[eệ]u', line, re.I)
            if m:
                vn['volume_mn'] = canon(m.group(1))
            m = re.search(r'gi[aá]\s*tr[iị]\s*GD\s*:?\s*[ĐđD][aạ]t\s*(' + NUM + ')', line, re.I) \
                or re.search(r'(' + NUM + r')\s*t[iỉỷy]\s*[đd]', line.split('GD', 1)[-1], re.I)
            if m:
                vn['value_bn'] = canon(m.group(1))
        elif 'khoi ngoai' in p:
            block = foreign
            m = re.search(r'mua\s*:?\s*(' + NUM + ')', body, re.I)
            if m:
                foreign['buy'] = canon(m.group(1)).lstrip('+')
            m = re.search(r'b[aá]n\s*:?\s*(' + NUM + ')', body, re.I)
            if m:
                foreign['sell'] = canon(m.group(1)).lstrip('+-')
        elif 'tu doanh' in p:
            block = prop
            m = re.search(r'kh[oớ]p\s*l[eệ]nh\s*:?\s*(' + NUM + ')', body, re.I)
            if m:
                prop['matched'] = canon(m.group(1))
            m = re.search(r'th[oỏ]a\s*thu[aậ]n\s*:?\s*(' + NUM + ')', body, re.I)
            if m:
                prop['putthrough'] = canon(m.group(1))
        elif 'rong' in p and block is not None:
            ns = nums(after_colon(line))
            if ns:
                v = ns[0]
                if 'ban rong' in p and not v.startswith('-'):
                    v = '-' + v.lstrip('+')
                block['net'] = v
    return vn, foreign, prop


TICKER_FILES = set()
TICK_RE = re.compile(r'(?<![A-Za-zÀ-ỹ])([A-Z][A-Z0-9]{2})(?![A-Za-zÀ-ỹ0-9])')


def tickers_of(text):
    found = []
    stop = set(ALIASES['not_tickers'])
    for t in TICK_RE.findall(text):
        if t not in stop and not t.isdigit() and t not in found:
            found.append(t)
    p = plain(text)
    for alias, t in ALIASES['ticker_aliases'].items():
        if re.search(r'(?<![a-z0-9])' + re.escape(alias) + r'(?![a-z0-9])', p) and t not in found:
            found.append(t)
    return found


def themes_of(text, section, tickers):
    p = plain(text)
    out = []
    for theme, cfg in ALIASES['themes'].items():
        if cfg.get('sections') and section not in cfg['sections']:
            continue
        kw = any(re.search(r'(?<![a-z0-9])' + re.escape(k) + r'(?![a-z0-9])', p) for k in cfg.get('keywords', []))
        tk = any(t in cfg.get('tickers', []) for t in tickers)
        if kw or tk:
            out.append(theme)
    return out


def news(lines, section):
    res = []
    for it in items(lines):
        tk = tickers_of(it) if section == 'corp' else []
        res.append({'text': it, 'tickers': tk, 'themes': themes_of(it, section, tk)})
    return res


# ---------------------------------------------------------------- checks
def close(a, b, tol):
    return a is not None and b is not None and abs(a - b) <= tol


def prev_csv_row(root, d):
    csv = root / 'invest' / 'data' / 'market-daily.csv'
    if not csv.exists():
        return None
    rows = [r.strip().split(',') for r in csv.read_text(encoding='utf-8').splitlines()[1:] if r.strip()]
    rows = [r for r in rows if r[0] < d.isoformat()]
    return rows[-1] if rows else None


def checks(b, root):
    c = []
    expect = {'vnindex': ['change', 'close', 'pct', 'volume_mn', 'value_bn'],
              'foreign': ['buy', 'sell', 'net'], 'prop': ['matched', 'putthrough', 'net']}
    for grp, keys in expect.items():
        for k in keys:
            if b[grp].get(k) in (None, ''):
                c.append(f'MISSING {grp}.{k}')
    for k in ('DXY', 'WTI', 'XAU', 'Nikkei 225', 'FTSE China 50', 'Nasdaq'):
        if k not in b['intl'] or not b['intl'][k].get('value'):
            c.append(f'MISSING intl.{k}')
    fo, pr, vn = b['foreign'], b['prop'], b['vnindex']
    if all(fo.get(k) for k in ('buy', 'sell', 'net')):
        ok = close(f(fo['buy']) - f(fo['sell']), f(fo['net']), 0.5)
        c.append(f"{'ok' if ok else 'FAIL'} foreign buy-sell={f(fo['buy']) - f(fo['sell']):.1f} vs net {fo['net']}")
    if all(pr.get(k) for k in ('matched', 'putthrough', 'net')):
        ok = close(f(pr['matched']) + f(pr['putthrough']), f(pr['net']), 0.5)
        c.append(f"{'ok' if ok else 'FAIL'} prop matched+putthrough={f(pr['matched']) + f(pr['putthrough']):.2f} vs net {pr['net']}")

    def pct_check(name, rec, tol):
        ch, v, pc = f(rec.get('change')), f(rec.get('value') or rec.get('close')), f(rec.get('pct'))
        if None in (ch, v, pc) or v == ch:
            return
        calc = ch / (v - ch) * 100
        c.append(f"{'ok' if close(calc, pc, tol) else 'FAIL'} {name} change/prev={calc:.2f}% vs {rec['pct']}%")
    pct_check('vnindex', vn, 0.02)
    for k, rec in b['intl'].items():
        tol = max(0.02, 10 ** -len((rec.get('pct') or '0.00').split('.')[-1]) * 0.6)
        pct_check(k, rec, tol)
    row = prev_csv_row(root, date.fromisoformat(b['date']))
    if row:
        b['prev_session'] = row[0]
        if vn.get('close') and not close(f(vn['close']), f(row[1]), 0.01):
            c.append(f"DIFF vnindex close {vn['close']} vs CSV {row[0]} {row[1]}")
        if fo.get('net') and not close(f(fo['net']), f(row[4]), 0.05):
            c.append(f"DIFF foreign net {fo['net']} vs CSV {row[0]} {row[4]} (report, do not change CSV)")
    return c


# ---------------------------------------------------------------- main
def build(texts, root, files):
    d = next((title_date(t) for t in texts if title_date(t)), None)
    if not d:
        return None
    sec = split_sections(texts)
    vn, foreign, prop = parse_vn(sec.get('vn_idx', []))
    b = {'date': d.isoformat(), 'weekday': WEEKDAY[d.isoweekday()], 'images': files,
         'prev_session': None, 'intl': parse_intl_idx(sec.get('intl_idx', [])),
         'vnindex': vn, 'foreign': foreign, 'prop': prop,
         'news_intl': news(sec.get('intl', []), 'intl'),
         'news_domestic': news(sec.get('domestic', []), 'domestic'),
         'news_corp': news(sec.get('corp', []), 'corp')}
    b['ticker_files'] = sorted({t for n in b['news_corp'] for t in n['tickers'] if t in TICKER_FILES})
    b['checks'] = checks(b, root)
    b['status'] = 'review' if any(x.startswith(('MISSING', 'FAIL')) for x in b['checks']) else 'ok'
    return b


def dump(b):
    """Compact JSON: one top-level key per line, one news item per line."""
    lines = []
    for k, v in b.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            body = ',\n  '.join(json.dumps(x, ensure_ascii=False) for x in v)
            lines.append(f'"{k}": [\n  {body}\n ]')
        else:
            lines.append(f'"{k}": {json.dumps(v, ensure_ascii=False)}')
    return '{\n' + ',\n'.join(lines) + '\n}\n'


def unstable(b, b2):
    """Flag numbers that the two OCR variants read differently."""
    if not b2:
        return
    for grp in ('intl', 'vnindex', 'foreign', 'prop'):
        a, c = b[grp], b2[grp]
        pairs = [((k, kk), v.get(kk), c.get(k, {}).get(kk)) for k, v in a.items() for kk in v] if grp == 'intl' \
            else [((k,), a.get(k), c.get(k)) for k in a]
        for key, x, y in pairs:
            if y is not None and x != y:
                b['checks'].append(f"FAIL unstable {grp}.{'.'.join(key)}: {x} vs {y} (view the image)")
    b['status'] = 'review' if any(x.startswith(('MISSING', 'FAIL')) for x in b['checks']) else 'ok'


def summary(b):
    vn, fo, pr = b['vnindex'], b['foreign'], b['prop']
    corp = b['news_corp']
    with_file = len(b['ticker_files'])
    bad = [x for x in b['checks'] if not x.startswith('ok')]
    return (f"{b['date']} {b['weekday']} | phiên {b['prev_session']} | VNI {vn.get('close')} {vn.get('pct')}% | "
            f"NN {fo.get('net')} | TD {pr.get('net')} | intl {len(b['news_intl'])} dom {len(b['news_domestic'])} "
            f"corp {len(corp)} | có file: {' '.join(b['ticker_files']) or '-'} | {b['status'].upper()}" + (f" | {'; '.join(bad)}" if bad else ''))


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    root = Path(a[a.index('--root') + 1]) if '--root' in a else Path.cwd()
    TICKER_FILES.update(p.stem for p in (root / 'invest' / 'tickers').glob('*.md'))
    out = Path(a[0])
    out.mkdir(parents=True, exist_ok=True)

    alt = {}
    if a[1] == '--from-text':
        groups = {'text': [Path(a[2]).read_text(encoding='utf-8')]}
        names = {'text': [Path(a[2]).name]}
    else:
        imgs = sorted(p for p in Path(a[1]).iterdir() if p.suffix.lower() in IMG_EXT)
        if not imgs:
            print('nothing to ingest')
            return 1
        tess = find_tesseract()
        if not tess:
            print('TESSERACT_MISSING: install with  winget install -e --id UB-Mannheim.TesseractOCR  '
                  '(or set $TESSERACT); fall back to viewing the images')
            return 2
        groups, names, last = {}, {}, None
        for img in imgs:
            t = ocr(tess, img, SCALES[0])
            t2 = ocr(tess, img, SCALES[1])
            d = title_date(t)
            key = d.isoformat() if d else last or 'unknown'
            last = key
            groups.setdefault(key, []).append(t)
            alt.setdefault(key, []).append(t2)
            names.setdefault(key, []).append(img.name)
            (out / key).mkdir(exist_ok=True)
            (out / key / f'{img.stem}.txt').write_text(t, encoding='utf-8')

    n = 0
    for key, texts in groups.items():
        b = build(texts, root, names[key])
        if b and key in alt:
            unstable(b, build(alt[key], root, names[key]))
        if not b:
            print(f'NO_TITLE_DATE in {names[key]}: view the image')
            continue
        (out / f"{b['date']}.json").write_text(dump(b), encoding='utf-8')
        print(summary(b))
        n += 1
    return 0 if n else 1


if __name__ == '__main__':
    sys.exit(main())
