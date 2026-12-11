"""Write invest/ notes from a reviewed MBS brief JSON (output of ocr_mbs.py).

Usage: python -I -X utf8 write_notes.py <repo_root> <brief.json> [--dry-run]

Writes:
  - invest/daily/YYYY/MM/<D>.md: created; if it already exists, a "## MBS (sáng DD/MM)"
    section is appended (existing lines are never touched)
  - an entry appended to invest/tickers/<X>.md for every tagged ticker that has a file
  - one entry per routed theme in invest/themes/<theme>.md, plus dong-von-ngoai (flows)
    and gia-hang-hoa (WTI, vàng) from the market numbers
Never creates ticker or theme files, never touches the CSV. Idempotent: a file that
already has an MBS entry for <D> is skipped. Keeps each file's CRLF/LF.

JSON fields the agent may edit before running: any item "text"; "tickers"; "themes";
"skip": true to drop an item (e.g. already in the daily note); "title" to set a short
heading for ticker entries.
"""
import json
import sys
from datetime import date
from pathlib import Path

ALIASES = json.loads((Path(__file__).resolve().parents[1] / 'references' / 'aliases.json').read_text(encoding='utf-8'))
MINUS = '−'


# ---------------------------------------------------------------- formatting
def vn(x, sign=False):
    """'1671.98' -> '1.671,98'; '-72.80' -> '−72,80'; sign=True adds '+'."""
    if x in (None, ''):
        return '?'
    s = str(x)
    neg = s.startswith('-')
    s = s.lstrip('+-')
    i, _, d = s.partition('.')
    i = f'{int(i):,}'.replace(',', '.') if i.isdigit() else i
    out = i + (',' + d if d else '')
    return (MINUS if neg else ('+' if sign else '')) + out


def dmy(d):
    return d.strftime('%d/%m/%Y')


def dm(iso):
    return date.fromisoformat(iso).strftime('%d/%m') if iso else '?'


def daily_rel(iso):
    d = date.fromisoformat(iso)
    return f'invest/daily/{d:%Y}/{d:%m}/{iso}'


def link(rel, alias):
    return f'[[{rel}|{alias}]]'


def tlink(t):
    return link(f'invest/tickers/{t}', t)


def thlink(th):
    return link(f'invest/themes/{th}', th)


def short(text, n=70):
    t = text.rstrip(' .;')
    if len(t) <= n:
        return t
    cut = t[:n].rsplit(' ', 1)[0]
    return cut.rstrip(' ,;:') + '…'


def net_word(v):
    return 'bán ròng' if str(v).startswith('-') else 'mua ròng'


# ---------------------------------------------------------------- content
class Brief:
    def __init__(self, root, b):
        self.root, self.b = root, b
        self.d = date.fromisoformat(b['date'])
        self.iso = b['date']
        self.files = {p.stem for p in (root / 'invest' / 'tickers').glob('*.md')}
        self.themes = {p.stem for p in (root / 'invest' / 'themes').glob('*.md')}
        self.src = f'bản tin sáng MBS {dmy(self.d)}'
        self.dlink = link(daily_rel(self.iso), self.iso)
        self.prev = b.get('prev_session')
        self.csv_prev = self._csv_row(self.prev)

    def _csv_row(self, iso):
        p = self.root / 'invest' / 'data' / 'market-daily.csv'
        if not iso or not p.exists():
            return None
        for r in p.read_text(encoding='utf-8').splitlines()[1:]:
            if r.startswith(iso + ','):
                return r.strip().split(',')
        return None

    def items(self, key):
        return [n for n in self.b.get(key, []) if not n.get('skip')]

    def ticker_refs(self, n):
        parts = []
        for t in n.get('tickers', []):
            parts.append(tlink(t) if t in self.files else f'{t} (chưa có file ticker)')
        return parts

    def theme_refs(self, n):
        return [thlink(t) for t in n.get('themes', []) if t in self.themes]

    # --- market lines
    def market_lines(self):
        vn_, fo, pr = self.b['vnindex'], self.b['foreign'], self.b['prop']
        L = []
        if self.prev and (self.root / f'{daily_rel(self.prev)}.md').exists():
            L.append(f'Chi tiết phiên: {link(daily_rel(self.prev), self.prev)}.')
        L.append(f"- **VN-Index {vn(vn_.get('pct'), True)}% ({vn(vn_.get('change'), True)} điểm) → {vn(vn_.get('close'))}.**")
        liq = f"- **Thanh khoản:** tổng KLGD {vn(vn_.get('volume_mn'))} triệu cp, tổng GTGD {vn(vn_.get('value_bn'))} tỷ (gồm cả thoả thuận"
        if self.csv_prev:
            liq += f'; khớp lệnh HoSE theo CSV là {vn(self.csv_prev[3])} tỷ'
        L.append(liq + ').')
        if fo:
            line = (f"- **Khối ngoại:** mua {vn(fo.get('buy'))} tỷ, bán {vn(fo.get('sell'))} tỷ, "
                    f"**{net_word(fo.get('net'))} {vn(str(fo.get('net', '')).lstrip('+-'))} tỷ**.")
            if self.csv_prev and fo.get('net') and abs(float(fo['net']) - float(self.csv_prev[4])) > 0.05:
                line += f' CSV ghi {vn(self.csv_prev[4], True)} tỷ (giữ số CSV).'
            L.append(line + f" → {thlink('dong-von-ngoai')}")
        if pr:
            L.append(f"- **Tự doanh:** khớp lệnh {vn(pr.get('matched'), True)} tỷ, thoả thuận {vn(pr.get('putthrough'), True)} tỷ, "
                     f"**{net_word(pr.get('net'))} {vn(str(pr.get('net', '')).lstrip('+-'))} tỷ**.")
        return L

    def intl_idx_lines(self):
        it = self.b['intl']
        def one(k, unit=''):
            r = it.get(k)
            if not r:
                return None
            s = f'{k} {vn(r["value"])}{unit}'
            if r.get('change'):
                s = f'{k} {vn(r["change"], True)} điểm → {vn(r["value"])}'
            return s + (f' ({vn(r["pct"], True)}%)' if r.get('pct') else '')
        a = [x for x in (one('DXY'), one('WTI', ' USD/thùng'), one('XAU', ' USD/oz')) if x]
        b = [x for x in (one('Nikkei 225'), one('FTSE China 50'), one('Nasdaq')) if x]
        L = []
        if a:
            L.append('  - ' + '. '.join(a).replace('XAU ', 'Vàng ') + f". → {thlink('gia-hang-hoa')}")
        if b:
            L.append('  - ' + '. '.join(b) + '.')
        return L

    def news_line(self, n, indent='  '):
        refs = self.theme_refs(n)
        return f"{indent}- {n['text'].rstrip(' ;.')}." + (f" → {' · '.join(refs)}" if refs else '')

    def corp_line(self, n):
        label = ', '.join(n.get('tickers', [])) or 'Khác'
        refs = [tlink(t) for t in n.get('tickers', []) if t in self.files] + self.theme_refs(n)
        nofile = [t for t in n.get('tickers', []) if t not in self.files]
        text = n['text'].rstrip(' ;.')
        head, sep, rest = text.partition(':')
        if sep and head.strip() in n.get('tickers', []):
            text = rest.strip()
        s = f"- **{label}:** {text}."
        if nofile:
            s += f" ({', '.join(nofile)} chưa có file ticker)"
        if refs:
            s += f" → {' · '.join(refs)}"
        return s

    # --- daily note
    def daily_body(self, heading_level='##'):
        h = heading_level
        L = [f"{h} Thị trường chung (phiên {dm(self.prev)}, theo MBS)"] + self.market_lines() + ['']
        L += [f'{h} Vĩ mô', '- **Quốc tế** (chỉ số đóng cửa phiên trước):'] + self.intl_idx_lines()
        L += [self.news_line(n) for n in self.items('news_intl')]
        dom = self.items('news_domestic')
        if dom:
            L += ['- **Trong nước:**'] + [self.news_line(n) for n in dom]
        L += ['', f'{h} Tin doanh nghiệp'] + [self.corp_line(n) for n in self.items('news_corp')]
        return L

    def daily_new(self):
        tags = ['daily', 'mbs', 'vnindex'] + sorted({t for k in ('news_intl', 'news_domestic', 'news_corp')
                                                     for n in self.items(k) for t in n.get('themes', [])})[:3]
        L = ['---', f'date: {self.iso}',
             f'source: "MBS — Tổng hợp thông tin sáng | {dmy(self.d)} (ảnh, inbox/_processed/mbs/)"',
             f"tags: [{', '.join(tags)}]", '---', '', f"# {self.iso} ({self.b['weekday']})", '']
        L += self.daily_body() + ['', '## Khuyến nghị', '- Bản tin MBS không đưa khuyến nghị.', '',
                                  '## Quyết định của mình', '- ']
        return '\n'.join(L) + '\n'

    def daily_append(self):
        L = ['', f'## MBS (sáng {dm(self.iso)})', f'Nguồn: {self.src} (ảnh, inbox/_processed/mbs/). Bản tin không đưa khuyến nghị.', '']
        L += self.daily_body('###')
        return '\n'.join(L) + '\n'

    # --- ticker / theme entries
    def ticker_entries(self):
        out = {}
        for n in self.items('news_corp'):
            for t in n.get('tickers', []):
                if t not in self.files:
                    continue
                others = [tlink(o) if o in self.files else f'{o} (chưa có file ticker)'
                          for o in n['tickers'] if o != t] + self.theme_refs(n)
                L = ['', f"### {self.dlink}: {n.get('title') or short(n['text'])}",
                     f"- **Tin (bản tin sáng MBS):** {n['text'].rstrip(' ;.')}."]
                if others:
                    L.append(f"- Liên quan: {' · '.join(others)}")
                L += [f'- Nguồn: {self.src}', '', '**Quyết định của mình:**']
                out.setdefault(t, []).append('\n'.join(L))
        return {t: '\n'.join(v) + '\n' for t, v in out.items()}

    def theme_entries(self):
        groups = {}
        for key in ('news_intl', 'news_domestic', 'news_corp'):
            for n in self.items(key):
                for th in n.get('themes', []):
                    groups.setdefault(th, []).append(n)
        out = {}
        fo, pr, it = self.b['foreign'], self.b['prop'], self.b['intl']
        extra = {}
        if fo.get('net'):
            x = [f"- Phiên {dm(self.prev)} theo MBS: mua {vn(fo.get('buy'))} tỷ, bán {vn(fo.get('sell'))} tỷ, "
                 f"**{net_word(fo['net'])} {vn(str(fo['net']).lstrip('+-'))} tỷ**."]
            if self.csv_prev and abs(float(fo['net']) - float(self.csv_prev[4])) > 0.05:
                x[0] += f' CSV ghi {vn(self.csv_prev[4], True)} tỷ (giữ số CSV).'
            if pr.get('net'):
                x.append(f"- Tự doanh: {net_word(pr['net'])} {vn(str(pr['net']).lstrip('+-'))} tỷ "
                         f"(khớp lệnh {vn(pr.get('matched'), True)}, thoả thuận {vn(pr.get('putthrough'), True)}).")
            extra['dong-von-ngoai'] = x
        comm = [f'{name} {vn(it[k]["value"])}{u} ({vn(it[k].get("pct"), True)}%)'
                for k, name, u in (('WTI', 'WTI', ' USD/thùng'), ('XAU', 'vàng', ' USD/oz'), ('DXY', 'DXY', ''))
                if it.get(k) and it[k].get('value')]
        if comm:
            extra['gia-hang-hoa'] = ['- ' + '; '.join(comm) + '.']
        for th in sorted(set(groups) | set(extra)):
            if th not in self.themes:
                continue
            title = ALIASES['themes'].get(th, {}).get('title', 'Bản tin sáng MBS')
            L = ['', f'### {self.dlink}: {title} (bản tin sáng MBS)'] + extra.get(th, [])
            for n in groups.get(th, []):
                refs = [tlink(t) for t in n.get('tickers', []) if t in self.files]
                L.append(f"- {n['text'].rstrip(' ;.')}." + (f" → {' · '.join(refs)}" if refs else ''))
            L += [f'- Nguồn: {self.src}', '', '**Quyết định của mình:**']
            out[th] = '\n'.join(L) + '\n'
        return out


# ---------------------------------------------------------------- io
def already(text, br):
    return br.dlink in text and br.src in text


def append(path, text, dry):
    b = path.read_bytes()
    nl = b'\r\n' if b'\r\n' in b else b'\n'
    if not dry:
        if not b.endswith(nl):
            b += nl
        path.write_bytes(b + text.replace('\n', nl.decode()).encode('utf-8'))


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    root, dry = Path(a[0]).resolve(), '--dry-run' in a
    br = Brief(root, json.loads(Path(a[1]).read_text(encoding='utf-8')))
    tag = '[dry-run] ' if dry else ''
    report = []

    dp = root / f'{daily_rel(br.iso)}.md'
    if not dp.exists():
        if not dry:
            dp.parent.mkdir(parents=True, exist_ok=True)
            dp.write_text(br.daily_new(), encoding='utf-8')
        report.append(f'{tag}created {dp.relative_to(root).as_posix()}')
    else:
        t = dp.read_text(encoding='utf-8')
        front = t.split('---', 2)[1] if t.startswith('---') else ''
        if 'MBS' in front or f'## MBS (sáng {dm(br.iso)})' in t:
            report.append(f'skip {dp.relative_to(root).as_posix()} (already has MBS)')
        else:
            append(dp, br.daily_append(), dry)
            report.append(f'{tag}appended MBS section to {dp.relative_to(root).as_posix()}')

    for kind, entries in (('tickers', br.ticker_entries()), ('themes', br.theme_entries())):
        for name, text in sorted(entries.items()):
            p = root / 'invest' / kind / f'{name}.md'
            if already(p.read_text(encoding='utf-8'), br):
                report.append(f'skip {kind}/{name} (already ingested)')
                continue
            append(p, text, dry)
            report.append(f'{tag}appended {kind}/{name}')
    print('\n'.join(report))
    if dry and '--show' in a:
        print('\n===== daily =====\n' + (br.daily_new() if not dp.exists() else br.daily_append()))
        for name, text in {**br.ticker_entries(), **br.theme_entries()}.items():
            print(f'===== {name} ====={text}')


if __name__ == '__main__':
    main()
