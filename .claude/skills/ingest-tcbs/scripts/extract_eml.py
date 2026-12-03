"""Extract TCBS "Cơ hội đầu tư" emails into clean Vietnamese text + a links/market JSON.

Usage: python -I -X utf8 extract_eml.py <out_dir> <eml-or-dir> [...]
       (pass inbox/tcbs as a directory: Git Bash cannot glob Vietnamese file names)

Read-only on the inbox. For each email writes <out_dir>/<YYYY-MM-DD>.txt and .json
and prints a one-line summary.
"""
import datetime as dt
import email
import html
import json
import re
import sys
import unicodedata
from email import policy
from pathlib import Path
from urllib.parse import unquote

WEEKDAYS = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy', 'Chủ Nhật']

# Non-ticker report title keywords -> cache code (keeps names stable across runs).
TOPIC_CODES = [
    ('mục 301', 'PORTS301', 'cảng'),
    ('mục 301', 'US301', None),
    ('dệt may', 'TEXTILE', None),
    ('ngành điện', 'POWER', None),
    ('dòng vốn ngoại', 'FFRM', None),
    ('cảng', 'PORTS', None),
    ('hóa chất', 'CHEM', None),
    ('hoá chất', 'CHEM', None),
    ('phân bổ', 'ALLOC', None),
    ('vĩ mô', 'MACRO', None),
    ('chứng khoán', 'SECURITIES', None),
    ('bất động sản', 'REALESTATE', None),
    ('ngân hàng', 'BANKS', None),
    ('trái phiếu', 'BONDS', None),
    ('quỹ', 'FUNDS', None),
]

INVISIBLE = re.compile('[͏‌​­⁠﻿]')


def real_url(u):
    """Unwrap an awstrack redirect and drop utm parameters."""
    u = html.unescape(u)
    if '/L0/' in u:
        u = u.split('/L0/', 1)[1]
        # awstrack appends /<n>/<message-id>/<signature>=NNN after the encoded target
        u = re.sub(r'/\d+/[0-9a-f]{16}-[^/]+/[^/]+$', '', u)
        u = unquote(u)
    u = re.sub(r'\?utm_.*$', '', u)
    return u


def html_to_text(body):
    t = re.sub(r'(?is)<(script|style).*?</\1>', '', body)
    t = re.sub(r'(?is)<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',
               lambda m: f'{m.group(2)} [{real_url(m.group(1))}]', t)
    t = re.sub(r'(?i)<br\s*/?>|</p>|</tr>|</div>|</li>|</h\d>', '\n', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    t = INVISIBLE.sub('', t)
    t = re.sub(r'[ \t\xa0]+', ' ', t)
    lines = [l.strip() for l in t.splitlines()]
    return '\n'.join(l for l in lines if l)


def vn_num(s):
    """'1.652,64' -> 1652.64 ; '8.113,4' -> 8113.4 ; '25.682' -> 25682."""
    s = s.strip().replace('−', '-')
    return float(s.replace('.', '').replace(',', '.'))


def topic_code(title):
    m = re.match(r'^([A-Z]{3})\s*-\s', title)
    if m:
        return m.group(1)
    low = title.lower()
    for kw, code, also in TOPIC_CODES:
        if kw in low and (also is None or also in low):
            return code
    ascii_ = unicodedata.normalize('NFKD', title).encode('ascii', 'ignore').decode()
    words = [w for w in re.findall(r'[A-Za-z0-9]+', ascii_) if len(w) > 2][:3]
    return ('_'.join(words) or 'REPORT').upper()


def section(text, start, ends):
    i = text.find(start)
    if i < 0:
        return ''
    j = min([k for k in (text.find(e, i + len(start)) for e in ends) if k > 0] or [len(text)])
    return text[i:j]


def parse_market(vn):
    m = {}
    r = re.search(r'VN-Index:\s*(Tăng|Giảm)[^0-9]*([\d.,]+)%.*?đóng cửa tại ([\d.,]+) điểm', vn, re.S)
    if r:
        m['change_pct'] = vn_num(r.group(2)) * (1 if r.group(1) == 'Tăng' else -1)
        m['vnindex'] = vn_num(r.group(3))
    r = re.search(r'khớp lệnh trên HoSE đạt ([\d.,]+) tỷ', vn)
    if r:
        m['liquidity_bn'] = vn_num(r.group(1))
    line = next((l for l in vn.splitlines() if l.startswith('Khối ngoại:')), '')
    r = re.search(r'(bán|mua) ròng[^0-9]*?([\d.,]+) tỷ đồng', line, re.I)
    if r:
        m['foreign_net_bn'] = vn_num(r.group(2)) * (-1 if r.group(1).lower() == 'bán' else 1)
    r = re.search(r'tỷ giá trung tâm[^.]*?ở mức ([\d.,]+) đồng/USD', vn)
    if r:
        m['usd_vnd'] = vn_num(r.group(1))
    return m


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for a in sys.argv[2:]:
        a = Path(a)
        # Git Bash cannot glob Vietnamese file names, so accept a directory too.
        paths += sorted(a.glob('*.eml')) if a.is_dir() else [a]
    if not paths:
        print('no .eml files found')
    for p in paths:
        msg = email.message_from_bytes(Path(p).read_bytes(), policy=policy.default)
        subj = str(msg['subject'] or '')
        d = re.search(r'(\d{2})/(\d{2})/(\d{4})', subj)
        if not d:
            print(f'SKIP {p}: no date in subject {subj!r}')
            continue
        date = dt.date(int(d.group(3)), int(d.group(2)), int(d.group(1)))
        body = msg.get_body(('html', 'plain')).get_content()
        text = html_to_text(body) if '<' in body else body
        # Vietnamese half only, up to the promotions block
        start = text.find('Kính gửi')
        vn = text[start if start >= 0 else 0:]
        for stop in ('Dear Valued customer', '4. Các ưu đãi'):
            k = vn.find(stop)
            if k > 0:
                vn = vn[:k]

        reports = []
        for line in section(vn, '1. Báo cáo phân tích mới', ['Xem toàn bộ báo cáo', '2. Cập nhật']).splitlines()[1:]:
            r = re.match(r'(.+?) \[(https?://\S+\.pdf)\]', line)
            if r:
                reports.append({'title': r.group(1).strip(), 'url': r.group(2), 'code': topic_code(r.group(1).strip())})

        recs, rec_tickers = [], set()
        for line in section(vn, '3. Khuyến nghị cổ phiếu', ['4. ']).splitlines()[1:]:
            r = re.match(r'([A-Z]{3}) \[(\S+)\] - (.+?) - ', line)
            if r:
                recs.append({'ticker': r.group(1), 'rating': r.group(3).strip(), 'oneclick_url': r.group(2)})
                rec_tickers.add(r.group(1))

        others, cur = [], ''
        heads = ('Thị trường chung', 'Vĩ mô', 'Ngành', 'Tin doanh nghiệp', '3. Khuyến nghị')
        for line in vn.splitlines():
            if line in heads or line.startswith('3. Khuyến nghị'):
                cur = line
            for t, u in re.findall(r'\b([A-Z]{3}) \[(https?://static\.tcbs\.com\.vn/oneclick/[A-Z0-9]+\.pdf)\]', line):
                if t not in rec_tickers and all(o['ticker'] != t for o in others):
                    others.append({'ticker': t, 'url': u, 'section': cur})

        data = {
            'date': date.isoformat(), 'weekday': WEEKDAYS[date.weekday()], 'subject': subj,
            'source_eml': Path(p).name, 'reports': reports, 'recommendations': recs,
            'oneclicks_other': others, 'market': parse_market(vn),
        }
        (out / f'{date}.txt').write_text(vn, encoding='utf-8')
        (out / f'{date}.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
        mk = data['market']
        missing = [k for k in ('vnindex', 'change_pct', 'liquidity_bn', 'foreign_net_bn', 'usd_vnd') if k not in mk]
        print(f"{date} ({data['weekday']}): {len(reports)} reports, "
              f"{len(recs)} recs [{', '.join(r['ticker'] + ' ' + r['rating'] for r in recs)}], "
              f"{len(others)} other 1-clicks; market={mk}" + (f' MISSING {missing}' if missing else ''))


if __name__ == '__main__':
    main()
