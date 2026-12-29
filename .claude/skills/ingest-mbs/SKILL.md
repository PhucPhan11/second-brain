---
name: ingest-mbs
description: Turns the MBS sources in inbox/mbs/ into invest/ notes (daily note, ticker and theme entries). Handles "Tổng hợp thông tin sáng ngày DD/MM/YYYY" morning-brief images (jpg/png) and "Báo cáo Chiến lược thị trường tuần DD/MM/YYYY" weekly strategy emails (.eml), including the linked web page and PDF. Use when the user asks to process, ingest or file the MBS images, the MBS email or the mbs inbox. Not for TCBS emails (use ingest-tcbs), and not for questions about notes that already exist.
---

# Ingest MBS morning-brief images and weekly strategy emails

Two kinds of source land in `inbox/mbs/`:
- **Images** (`jpg`/`png`): the daily morning brief. Follow **Steps** below.
- **`.eml`**: the weekly strategy report. Follow **Weekly strategy email** near the end.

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
`ls "$ROOT/inbox/mbs"`. If it is empty, reply "nothing to ingest" and stop. If it only has `.eml` files, go to **Weekly strategy email**.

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

## Weekly strategy email

The email is only a short summary. The content is in the PDF linked from the MBS web page (about 27 pages, with a text layer, so no OCR).

### W1: Fetch
```bash
$PY "$SK/weekly_report.py" "$OUT" "$ROOT/inbox/mbs" --root "$ROOT"
```
- It prints `OK`/`FAIL` per email. On `FAIL`, report the reason. Never fill in content that was not read.
- Read `$OUT/<date>.raw.txt` (prose and table rows in the right order). Use `<date>.layout.txt`, or `pdftotext -table -f <page> -l <page>`, only for the bar-chart pages (index contribution, sector performance). In `raw`, the names and values on those pages come out as separate lists.
- `<date>` is the date in the subject, which may be earlier than the day the email was sent.

### W2: Write the notes
Formats are in `ingest-tcbs/references/note-formats.md`, with `MBS:` instead of `TCBS:`. Live example: `invest/daily/2026/12/2026-12-28.md` and the entries that link to it.
- **Daily** `invest/daily/YYYY/MM/<date>.md`: week recap, macro, MBS view, recommendations, portfolio table, `Quyết định của mình`. Say at the top that the figures are for the **previous week**. If the note exists, append a `## MBS (chiến lược tuần DD/MM)` section instead.
- **Theme `chien-luoc-thi-truong-mbs`**: always append an entry with support, resistance, the cautious scenario, sectors to watch and the portfolio table.
- **Other themes**, when the report has real content for them: `vi-mo-viet-nam` (OMO, FX swap, interbank and exchange rates, Fed), `nganh-ngan-hang`, `dong-von-ngoai` (foreign and proprietary flows), `gia-hang-hoa`, `nganh-chung-khoan` (liquidity), `nganh-bat-dong-san`.
- **Tickers in "Danh mục cổ phiếu tiêu biểu"** (target price, 2026 forecast, thesis): append an entry. The portfolio is monthly, so skip a ticker whose target and thesis have not changed since the last report. Create the file if it is missing (unlike the morning brief); check the company name and exchange first, because the report does not give them.
- **`reports/index.md`**: one row for the PDF.
- **`market-daily.csv`**: never written. The report only has weekly averages.

Rules:
- The portfolio has target prices but no rating. Write `MBS: giá mục tiêu <x> đ (<date>)`; never "Mua".
- Compare MBS's upside column with the closing prices on the performance pages. If they do not match, keep MBS's number and add the recalculated one, labelled as ours.
- When MBS and TCBS disagree (foreign YTD, Brent…), keep both, with sources.

### W3: Check the numbers and move the email
- Check every number you wrote against `<date>.raw.txt`. Only recalculated values and figures quoted from other notes may be missing there.
- Move the `.eml` to `inbox/_processed/mbs/`, then continue from Step 6.

## Fallback (no Tesseract, or OCR unusable)
- View the images with the Read tool (about 400–500 tokens each).
- Write `$OUT/<date>.json` by hand in the same shape as `ocr_mbs.py` output: `date`, `weekday`, `prev_session`, `intl`, `vnindex`, `foreign`, `prop`, `news_intl`/`news_domestic`/`news_corp` items with `text`, `tickers`, `themes`.
- Then continue from Step 4. Copy numbers exactly; write `(không đọc rõ)` for anything unreadable and list it in the report.
- Do not put the broker's personal name in the notes; "MBS" is the source.
