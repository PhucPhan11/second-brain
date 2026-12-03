# Note formats for TCBS ingest

Templates are in Vietnamese, like the notes. Placeholders are in `<angle brackets>`. Live examples to copy from: `invest/daily/2026/12/2026-12-01.md`, `invest/tickers/VJC.md`, `invest/themes/nganh-dien.md`, the last rows of `invest/reports/index.md`.

Writing style: short bullets, one fact per bullet, Vietnamese number format (`1.652,64`, `−0,38%`, "tỷ" for tỷ đồng). Keep TCBS's view and your own decision separate. Never invent a recommendation: if a report says it gives none, write that.

## Daily note: `invest/daily/YYYY/MM/YYYY-MM-DD.md`

```markdown
---
date: <YYYY-MM-DD>
source: "TCBS — Cơ hội đầu tư | <DD/MM/YYYY> (email, inbox/_processed/tcbs/)"
tags: [daily, tcbs, vnindex, <2–4 topic tags>]
---

# <YYYY-MM-DD> (<weekday from JSON>)

## Thị trường chung
- **VN-Index <±x,xx%> (<±điểm> điểm) → <đóng cửa>**, <one-line context>.
- <sector drivers: kéo giảm / nâng đỡ>
- **Thanh khoản:** khớp lệnh HoSE <x> tỷ (<y> triệu cp), <±% vs previous session>, <±% vs 30-session average>. Tổng GTGD <z> tỷ, trong đó thoả thuận <t> tỷ.
- **Khối ngoại:** <bán/mua> ròng <x> tỷ trên HoSE. Bán mạnh <...>; mua ròng <...>. Luỹ kế từ đầu năm <...>.
- **Kỹ thuật:** <MA levels, resistance, support>.

## Vĩ mô
- **Trong nước:**
  - Tỷ giá trung tâm <x> đ/USD (<±y> đ).
  - <other items> → [[invest/themes/<theme>|<theme>]]
- **Quốc tế:**
  - <US stocks, Asia, commodities>

## Ngành            <!-- only if the email has a "Ngành" section -->
- **<Ngành>:** <news> → [[invest/themes/<theme>|<theme>]]

## Tin doanh nghiệp
- **<MÃ>:** <news>. → [[invest/tickers/<MÃ>|<MÃ>]]      <!-- or "(chưa có file ticker)" -->

## Khuyến nghị
- TCBS: <Nắm giữ/Chờ mua/Mua/...> <MÃ> (<YYYY-MM-DD>). Lý do: <1–2 lines>. → [[invest/tickers/<MÃ>|<MÃ>]]
- TCBS: <view from each report, worded as the report words it> (<YYYY-MM-DD>). → [[...]]

## Báo cáo mới
Danh sách đầy đủ ở [[invest/reports/index|reports/index]].
- **<Report title, short>:** <2-line takeaway>. → [[invest/tickers/<MÃ>|<MÃ>]] / [[invest/themes/<theme>|<theme>]]

## Quyết định của mình
- 
```

## CSV row: `invest/data/market-daily.csv`

`date,vnindex,change_pct,liquidity_bn,foreign_net_bn,usd_vnd`, e.g. `2026-12-02,1669.74,-0.38,9214.9,-1510.0,25700`.
- Use a dot as the decimal separator and no thousands separator.
- `liquidity_bn` is the HoSE matched value only.
- `foreign_net_bn` is negative for net selling.
- `usd_vnd` is the State Bank central rate.

Append in date order.

## Ticker entry (append to an existing `invest/tickers/<MÃ>.md`)

```markdown

### [[invest/daily/<YYYY>/<MM>/<YYYY-MM-DD>|<YYYY-MM-DD>]]: <Khuyến nghị trong bản tin | Báo cáo cập nhật KQKD Q3/2026 (TCBS, đề ngày DD/MM) | short news title>
- **TCBS: <rating or quoted view> (<YYYY-MM-DD>).** <condition to act, if given>
- **KQKD <kỳ>:** <revenue, profit, margins, plan progress>
- **Luận điểm:** <sub-bullets>
- **Rủi ro:** <sub-bullets>
- **Dự phóng TCBS <năm>:** <profit, EPS, forward P/E>
- Giá <x> đ (<ngày>); vốn hoá <y> tỷ; P/E <..>; P/B <..>.
- **1-click (lấy ngày <D/M>):** giá <x> nghìn đ; vốn hoá <y> tỷ; P/E; P/B; cổ tức; TCRating <z>/5.
- Chi tiết ngành: [[invest/themes/<theme>|<theme>]]
- Nguồn: [Báo cáo TCBS <MÃ> <kỳ>](<pdf url>) · [1-click <MÃ>](https://static.tcbs.com.vn/oneclick/<MÃ>.pdf) · bản tin TCBS <DD/MM/YYYY>

**Quyết định của mình:**
```

1-click page 1 header line format: `<MÃ> <SÀN> Vốn hóa GTGD P/E P/B Cổ tức Giá TCRating …`, followed by the values, e.g. `14,736  78.8 … 8.1 2.0 8.5% 35.3 … 3.8 /5`. Note that these numbers use a comma for thousands and a dot for decimals.

## New ticker file header (only for a ticker with its own report or recommendation)

```markdown
# <MÃ>: <Tên công ty> (<HOSE|HNX|UPCoM>)

<one-line description of the business>. File ghi dồn, mới nhất ở dưới.

---
```
Then the first entry, as above. Take the company name and exchange from the report's page 1, e.g. `HOSE · GEE · CTCP Công nghiệp GELEX`.

## Theme entry (append to `invest/themes/<kebab>.md`)

```markdown

### [[invest/daily/<YYYY>/<MM>/<YYYY-MM-DD>|<YYYY-MM-DD>]]: <title>
**<Sub-heading>:**
- <bullets; tables allowed for per-ticker comparisons>
- Liên quan: [[invest/tickers/<MÃ>|<MÃ>]] · [[invest/themes/<other>|<other>]]
- Nguồn: [<report name>](<pdf url>) · bản tin TCBS <DD/MM/YYYY>

**Quyết định của mình:**
```
New theme header: `# <Tên chủ đề>` + `Chủ đề …. File ghi dồn, mới nhất ở dưới.` + `---`. Check `ls invest/themes` first. Existing themes include: us-section-301, vi-mo-viet-nam, nganh-cang-bien, nganh-chung-khoan, nganh-hoa-chat, nganh-bat-dong-san, nganh-det-may, nganh-dien, nganh-ngan-hang, dong-von-ngoai, thi-truong-trai-phieu, phan-bo-tai-san-tcbs, thuong-mai-dien-tu-ban-le, ket-qua-kinh-doanh-thi-truong.

## `invest/reports/index.md` rows (append; escape the pipe inside wikilinks as `\|`)

```markdown
| [[invest/daily/2026/12/2026-12-01\|2026-12-01]] | Phân tích | CII | CII - Cập nhật KQKD Q3/2026 | [PDF](<url>) | [[invest/tickers/CII\|CII]] |
| [[invest/daily/2026/12/2026-12-01\|2026-12-01]] | Phân tích | Chủ đề | Cập nhật Ngành Điện - Q3/2026 | [PDF](<url>) | [[invest/themes/nganh-dien\|nganh-dien]] |
| [[invest/daily/2026/12/2026-12-01\|2026-12-01]] | 1-click | VJC | Báo cáo 1-click VJC (khuyến nghị Chờ mua) | [PDF](<url>) | [[invest/tickers/VJC\|VJC]] |
| [[invest/daily/2026/12/2026-12-01\|2026-12-01]] | 1-click | HDB | Báo cáo 1-click HDB | [PDF](<url>) | (chưa fetch) |
```
The Ngày column is the email date. Write a report's own date (e.g. "đề ngày 27/11") in the ticker or theme entry instead.
