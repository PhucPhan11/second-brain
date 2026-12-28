---
name: ingest-tcbs
description: Turns TCBS "Cơ hội đầu tư" newsletter emails in inbox/tcbs/*.eml into invest/ notes (daily notes, market-daily.csv rows, tickers, themes, reports/index), reading the linked TCBS PDF reports. Use when the user asks to process, ingest or file the TCBS mails or the tcbs inbox. Not for other newsletters (The Batch is ai/), and not for questions about notes that already exist.
---

# Ingest TCBS emails

Conventions come from the `## invest/` section of CLAUDE.md:
- Recommendations are written as `TCBS: … (YYYY-MM-DD)`, always separate from `Quyết định của mình`.
- tickers/ and themes/ are append-only.
- Every entry links back to its daily note.

Templates are in `references/note-formats.md`; read it before writing.

Set these once, in Git Bash, at the repo root:

```bash
ROOT="$(git rev-parse --show-toplevel)"; SK="$ROOT/.claude/skills/ingest-tcbs/scripts"
OUT="<session scratchpad>/tcbs"     # any scratch folder outside the repo
PY="python -I -X utf8"              # -X utf8 is required: the console is cp1252
```

Pass folders, not globs, for the inbox. Git Bash cannot glob the Vietnamese file names (`Cơ hội đầu tư _ DD_MM_YYYY.eml`).

## Steps

### Step 1: Check the inbox
Run `$PY -c "import pathlib;print(len(list(pathlib.Path('$ROOT/inbox/tcbs').glob('*.eml'))))"`. If it prints 0, reply "nothing to ingest" and stop.

### Step 2: Extract the emails
```bash
$PY "$SK/extract_eml.py" "$OUT" "$ROOT/inbox/tcbs"
```
- Each email gets one summary line: date, weekday, reports, recommendations, other 1-clicks, and market numbers. If it prints `MISSING`, find that number by hand in `<date>.txt`.
- Read every `$OUT/<date>.txt` (the Vietnamese half only, with real URLs) and `$OUT/<date>.json` (`reports`, `recommendations`, `oneclicks_other`, `market`).
- Check for dates that already have a daily note (`ls invest/daily/YYYY/MM/`). Never overwrite one; ask the user if it happens.

### Step 3: Check scope
```bash
$PY "$SK/fetch_pdfs.py" "$ROOT" --count-only "$OUT"
```
- By default, every analysis report and the 1-click of each recommended ticker are read.
- If more than 25 PDFs are not cached yet, ask the user: all, priority only, or email only. Priority means sector, theme and macro reports, reports on tickers that already have a file, and the 1-clicks of recommended tickers.
- The 1-clicks of tickers named in the foreign-flow and news sections (`oneclicks_other`) are never fetched. They only go into reports/index as `(chưa fetch)`.

### Step 4: Fetch and read the PDFs
```bash
$PY "$SK/fetch_pdfs.py" "$ROOT" "$OUT"
```
- PDFs go to `inbox/_cache/tcbs/<date>/` (gitignored) as `R_<code>` for reports and `1C_<TICKER>` for 1-clicks, each with a `.txt` and a `.p1.txt` file.
- **Read every `.p1.txt`.** Page 1 of a TCBS report is the whole summary: view or recommendation, key numbers, highlights, things to watch, forecast, and price/valuation.
- Open later pages only when a note needs them, by grepping the `.txt` (pages are separated by `\f`):
  - per-ticker tables in sector reports
  - the "Mức độ hấp dẫn" / "Quan điểm" section of sector reports
  - a theme's sector breakdown
- **Tables come out misaligned** in layout text. Read them with `$PY "$SK/fetch_pdfs.py" --raw <pdf> <page>`.
- A 1-click page 1 is a chart sheet. Only its header line matters: market cap, trading value, P/E, P/B, dividend, price, TCRating. The format is in note-formats.md.
- **Recommendations:** write each report's view in its own words ("hấp dẫn để đầu tư", "chưa hấp dẫn", "Nắm giữ", "Chờ mua"). If a report says it gives no buy/sell recommendation (sector reports often do), write that explicitly. Never turn a sector ranking into a recommendation.
- If a PDF `FAIL`s, list it in reports/index as `(chưa fetch: <reason>)` and do not make up its content.

### Step 5: Write the daily notes
Write one file per email at `invest/daily/YYYY/MM/YYYY-MM-DD.md`, following the template. Take the weekday from the JSON. If an email mentions a session that has no email of its own, say so in the final report; do not create a daily note for it.

### Step 6: Append the CSV rows
Append one row per email to `invest/data/market-daily.csv`, in date order, from `market` in the JSON (double-check against the text). Liquidity is the HoSE matched value, foreign net is negative when selling, and the rate is the central rate.

### Step 7: Update tickers
- **Ticker file exists** (`ls invest/tickers`): append an entry at the bottom.
- **No file yet:** create one only if the ticker has its own report or a recommendation in the email. Tickers that appear only in news or foreign-flow lines stay in the daily note, marked "(chưa có file ticker)".
- Corporate news about a ticker that has a file is appended to that file as a short entry.

### Step 8: Update themes
Append to the matching theme. Create a new kebab-case theme only for a new sector or macro topic with real content, such as a sector report.
- Macro items (rates, PMI, credit ratings, policy) go to `vi-mo-viet-nam`.
- Foreign flows go to `dong-von-ngoai`.
- Section 301 news goes to `us-section-301`.

### Step 9: Update reports/index
Append one row per report and per 1-click to `invest/reports/index.md`, with the email date in the Ngày column. Escape `|` as `\|` inside wikilinks.

### Step 10: Move the emails
```bash
$PY -c "import pathlib,shutil;src=pathlib.Path('$ROOT/inbox/tcbs');dst=pathlib.Path('$ROOT/inbox/_processed/tcbs');[shutil.move(str(f),str(dst/f.name)) for f in src.glob('*.eml')]"
```

### Step 11: Verify
```bash
$PY "$SK/check.py" "$ROOT" --fix
```
It checks:
- that wikilinks resolve
- that tickers/themes/reports/data are append-only
- the CSV format
- that the inbox is empty

`--fix` also normalizes mixed CRLF/LF line endings in modified files and cleans up `bash.exe.stackdump` crash dumps from Git Bash. Fix every reported problem, then rerun until it prints `all checks passed`.

### Step 12: Notify investary
Once `check.py` prints `all checks passed`, open or comment on the investary issue as described in CLAUDE.md, "Báo investary sau mỗi lần cập nhật". List only the files this run wrote.

### Step 13: Report
Reply with a few lines:
- the daily notes, tickers (new and updated), themes and CSV rows written
- the PDFs read, failed and skipped
- data caveats: reports with no recommendation, sessions with no email, numbers that disagree between sources
- the investary issue link

Do not commit.

The Stop hook will then ask for `/graphify . --update`; run it as CLAUDE.md says. Many untouched notes may show as changed after a checkout: that is CRLF vs LF only. Compare MD5 of the LF-normalized bytes against `graphify-out/manifest.json`, re-extract only the files whose content really changed, and re-stamp the line-ending-only ones with their current hash.
