---
name: ingest-mbs
description: Turns the MBS sources in inbox/mbs/ into invest/ notes (daily note, ticker and theme entries). Handles "Tổng hợp thông tin sáng ngày DD/MM/YYYY" morning-brief images (jpg/png) and any MBS Research email (.eml): weekly strategy, sector, stock and covered-warrant reports, including the linked web page and PDF. Use when the user asks to process, ingest or file the MBS images, the MBS email or the mbs inbox. Not for TCBS emails (use ingest-tcbs), and not for questions about notes that already exist.
---

# Ingest MBS morning-brief images and MBS Research emails

Two kinds of source land in `inbox/mbs/`:
- **Images** (`jpg`/`png`): the daily morning brief. Follow **Steps** below.
- **`.eml`**: MBS Research reports. Follow **MBS Research emails** near the end.

If both are present, do the images first. Run the shared steps (Verify, Notify investary, Report) once for both.

The MBS brief is a broker's morning summary sent as images. It has no reports, PDFs or recommendations, only:
- **Image 1:** international indices (DXY, WTI, vàng, Nikkei, FTSE China 50, Nasdaq), VN-Index of the **previous session**, khối ngoại, tự doanh, international news.
- **Image 2:** domestic news (Tin trong nước) and corporate news (Tin doanh nghiệp).

Scripts do the OCR and the note writing, so the agent only reviews a compact JSON. **Do not open the images** unless a step below says so.

```bash
ROOT="$(git rev-parse --show-toplevel)"; SK="$ROOT/.claude/skills/ingest-mbs/scripts"
OUT="<session scratchpad>/mbs"      # any scratch folder outside the repo
PY="python -I -X utf8"
```

Setup (once): Tesseract (`winget install -e --id UB-Mannheim.TesseractOCR`), `vie` + `eng` traineddata in `.claude/skills/ingest-mbs/tessdata/` (gitignored, from `tesseract-ocr/tessdata_best`), and `pip install pillow`. Pillow is needed for the 4×/5× upscaling; without it the digits are much less reliable.

How the OCR stays honest: each image is read twice (4× and 5× upscale, `vie+eng`, about 35 s for two images). Each pass alone misreads a digit or two; any number the passes disagree on becomes a `FAIL unstable …` check. Diacritics in news text are often slightly off (`Tiên` for `Tiền`, `cô tức` for `cổ tức`); fix them in Step 3.

## Steps

### Step 1: Check the inbox
`ls "$ROOT/inbox/mbs"`. If it is empty, reply "nothing to ingest" and stop. If it only has `.eml` files, go to **MBS Research emails**.

### Step 2: OCR and parse
```bash
$PY "$SK/ocr_mbs.py" "$OUT" "$ROOT/inbox/mbs" --root "$ROOT"
```
- It prints one line per brief: date, previous session, VN-Index, khối ngoại, tự doanh, item counts, tickers with files, `OK`/`REVIEW` and any non-ok checks.
- `TESSERACT_MISSING` (exit 2): go to **Fallback** below.
- Read `$OUT/<date>.json` only. Number fields are canonical strings (`"-72.80"`). `checks` has:
  - arithmetic checks (khối ngoại mua − bán = ròng, tự doanh khớp + thoả thuận = ròng, index change vs %)
  - `unstable` numbers, where the two OCR passes disagree. The JSON holds the 4× reading; check the image for the right one.
  - `MISSING` fields
  - `DIFF` lines against the CSV row of the previous session (report these, never change the CSV)

### Step 3: Review the JSON (edit it in place)
- Fix obvious OCR typos in `text` (Vietnamese diacritics, ticker letters, names). Never add facts that are not in the brief.
- `tickers`: remove false positives, add missing ones. Only tickers that have a file get entries. Others are written as "(chưa có file ticker)".
- `themes`: adjust the routing (config in `references/aliases.json`; add aliases/keywords there when a miss is likely to repeat).
- `"skip": true` drops an item; `"title": "…"` sets the ticker-entry heading.
- **Open an image only when** `status` is `REVIEW` (a `FAIL` or `MISSING` check), or when a text is too garbled to fix. Open just the image that holds the field (market numbers and international news are on image 1, domestic and corporate news on image 2). Write the corrected value into the JSON and rerun nothing.

### Step 4: Write the notes
```bash
$PY "$SK/write_notes.py" "$ROOT" "$OUT/<date>.json" --dry-run      # add --show to print the text
$PY "$SK/write_notes.py" "$ROOT" "$OUT/<date>.json"
```
- **Daily note** `invest/daily/YYYY/MM/<date>.md`: created if it is missing. If it exists (e.g. TCBS got there first), a `## MBS (sáng DD/MM)` section is appended instead. Before doing that, mark items already in the note with `"skip": true`.
- **Tickers:** an entry is appended to every tagged ticker that has a file. Ticker files are never created.
- **Themes:** an entry is appended per routed theme, plus `dong-von-ngoai` (flows) and `gia-hang-hoa` (WTI, vàng).
- **CSV:** never written. If the previous session has no row, say so in the report (MBS "Giá trị GD" is the total, not matched-only, and the brief has no central rate).
- It is idempotent: files that already have an MBS entry for the date are skipped.

### Step 5: Move the images
```bash
mkdir -p "$ROOT/inbox/_processed/mbs" && mv "$ROOT/inbox/mbs/<file>" "$ROOT/inbox/_processed/mbs/<file>"
```
The images are gitignored (`inbox/**/*.jpg|jpeg|png`), like TCBS `.eml` files: only the notes in `invest/` are committed.

### Step 6: Verify
```bash
$PY "$ROOT/.claude/skills/ingest-tcbs/scripts/check.py" "$ROOT" --fix
```
Confirm `inbox/mbs/` is empty. Fix everything until it prints `all checks passed`.

### Step 7: Notify investary
Once `check.py` prints `all checks passed`, open or comment on the investary issue as described in CLAUDE.md, "Báo investary sau mỗi lần cập nhật". List only the files this run wrote.

### Step 8: Report
A few lines: daily note, tickers and themes written, items you corrected or skipped, any `DIFF`/`FAIL` checks, the investary issue link. Do not commit. `inbox/` is in `.graphifyignore`, so the images never reach the graph. The Stop hook will still ask for `/graphify . --update` for the changed notes; run it as CLAUDE.md says.

## MBS Research emails

The email is only a short summary. The content is in the PDF linked from the MBS web page, which has a text layer, so no OCR.

### W1: Fetch
```bash
$PY "$SK/mbs_report.py" "$OUT" "$ROOT/inbox/mbs" --root "$ROOT"
```
- It prints `OK`/`FAIL` per email, with `[kind]`, the date and the page count. On `FAIL`, report the reason. Never fill in content that was not read.
- Files are named `<date>_<slug>`. `<date>` is the publish date on the web page, which may be earlier than the day the email was sent. If it prints `date from SEND DATE`, check the date in the PDF.
- Read all of `<name>.raw.txt` (prose and table rows in the right order), except the disclaimer. Use `<name>.layout.txt`, or `pdftotext -table -f <page> -l <page>`, only for charts and tables that `raw` splits into separate lists.
- Compare `<name>.email.txt`, `<name>.page.txt` and the PDF. They can disagree on numbers or ratings; use the PDF and note the difference.

### W2: Write the notes
Formats are in `ingest-tcbs/references/note-formats.md`, with `MBS:` instead of `TCBS:`.

| Kind | Daily note | Themes | Tickers |
|---|---|---|---|
| `weekly` | week recap, macro, MBS view, portfolio table | always `chien-luoc-thi-truong-mbs`; others with real content (`vi-mo-viet-nam`, `nganh-ngan-hang`, `dong-von-ngoai`, `gia-hang-hoa`, `nganh-chung-khoan`, `nganh-bat-dong-san`) | "Danh mục cổ phiếu tiêu biểu" |
| `strategy` | main points | the matching theme (e.g. FTSE → `dong-von-ngoai`) | only the few most affected |
| `sector` | ratings, one line per ticker | the sector theme, with a table of ratings or forecasts | every ticker with a rating, target or own forecast |
| `stock` | rating and key results | the sector theme, if it adds something for the sector | that ticker |
| `warrant` | market breadth and value | `chung-quyen` | none |

Live examples: `weekly` 2026-12-28, `sector` 2026-12-03 and 2026-12-24, `stock` and `strategy` 2026-09-10, `warrant` 2026-10-23.

- **Daily** `invest/daily/YYYY/MM/<date>.md`. If the note exists, append a `## MBS (<report>)` section and change nothing else. For a weekly report, say at the top that the figures are for the **previous week**.
- **Ticker files** are created when missing if the report gives a rating, a target or its own forecast (unlike the morning brief). Check the company name and exchange first if the report does not give them.
- The weekly portfolio is monthly, so skip a ticker whose target and thesis have not changed since the last report.
- **`reports/index.md`**: one row per PDF.
- **`market-daily.csv`**: never written.

Rules:
- Use MBS's own rating words (KHẢ QUAN, TRUNG LẬP, KÉM KHẢ QUAN) with the target: `MBS: KHẢ QUAN, giá mục tiêu <x> đ (<date>)`. When there is no rating, write that; never turn a target or a forecast into "Mua".
- Give the price and date behind each target. If MBS's upside does not match its own prices, keep MBS's number and add the recalculated one, labelled as ours.
- When MBS and TCBS disagree, keep both, with sources.
- **Old reports:** use the real report date, create the daily note if needed (say that it has no session data), and append at the bottom of tickers and themes with `(ghi bổ sung DD/MM/YYYY)` in the heading. If a later report replaces a target, say so in the older entry when writing it.

### W3: Check the numbers and move the emails
- Check every number you wrote against that report's `raw`, `page` and `email` text. Only recalculated values and figures quoted from other notes may be missing there.
- Move the `.eml` files to `inbox/_processed/mbs/`, then continue from Step 6.

## Fallback (no Tesseract, or OCR unusable)
- View the images with the Read tool (about 400–500 tokens each).
- Write `$OUT/<date>.json` by hand in the same shape as `ocr_mbs.py` output: `date`, `weekday`, `prev_session`, `intl`, `vnindex`, `foreign`, `prop`, `news_intl`/`news_domestic`/`news_corp` items with `text`, `tickers`, `themes`.
- Then continue from Step 4. Copy numbers exactly; write `(không đọc rõ)` for anything unreadable and list it in the report.
- Do not put the broker's personal name in the notes; "MBS" is the source.
