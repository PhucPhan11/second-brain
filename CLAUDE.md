When I say "remember X" (or "remeber X"), run: python tools/capture.py "X"

## Cấu trúc theo lĩnh vực

Repo được tổ chức theo lĩnh vực. Phần dùng chung nằm ở gốc, kiến thức của từng lĩnh vực nằm trong thư mục riêng.

```
second-brain/
├── inbox/        # email/tài liệu thô chưa xử lý, chia theo nguồn (inbox/the-batch/, inbox/tcbs/…); .eml không commit
├── notes/        # note vận hành, do dream ghi
├── log/          # bullet "remember X" trong ngày (tools/capture.py)
├── archive/      # log đã dream xong
├── index.md, hot.md
├── tools/
├── ai/           # lĩnh vực AI
│   ├── sources/<tên-nguồn>/YYYY-MM-DD.md   # tóm tắt từng số newsletter/nguồn
│   ├── knowledge/<khái-niệm>.md            # note khái niệm, chắt lọc từ sources
│   └── applied/                            # (khi cần) áp dụng thực tế
└── invest/       # lĩnh vực đầu tư
    ├── daily/YYYY/MM/YYYY-MM-DD.md         # nhật ký thị trường theo ngày
    ├── outlook/YYYY.md                     # báo cáo triển vọng/chiến lược năm
    ├── tickers/<MÃ>.md                     # mỗi mã một file, ghi dồn
    ├── themes/<chủ-đề>.md                  # chủ đề vĩ mô kéo dài, ghi dồn
    ├── reports/index.md                    # danh sách báo cáo phân tích
    └── data/market-daily.csv               # số liệu thị trường theo ngày
```

Quy ước chung:
- Mỗi lĩnh vực tự tổ chức thư mục theo mục đích của nó, và cấu trúc được mô tả trong mục riêng của lĩnh vực bên dưới. Không đặt thư mục của lĩnh vực nào ở gốc repo.
- Wikilink nội bộ dùng đường dẫn đầy đủ tính từ gốc repo (không có `.md`), vì nhiều file trùng tên theo ngày. Ví dụ `[[ai/sources/the-batch/2026-11-27]]`. Muốn hiển thị gọn thì thêm alias: `[[invest/daily/2026/11/2026-11-27|2026-11-27]]`.
- Mỗi lĩnh vực có skill ingest riêng để chuyển file trong `inbox/<nguồn>/` thành note của lĩnh vực đó. Hiện có `/ingest-tcbs` (`.claude/skills/ingest-tcbs/`) cho `inbox/tcbs/` → `invest/`, và `/ingest-mbs` (`.claude/skills/ingest-mbs/`) cho ảnh bản tin sáng và email MBS Research (chiến lược, ngành, cổ phiếu, chứng quyền) `inbox/mbs/` → `invest/`; các nguồn khác (vd `inbox/the-batch/`) vẫn làm thủ công.
- Skill dream và `tools/capture.py` chỉ làm việc với `notes/`, `log/`, `index.md`, `hot.md` ở gốc, không đụng tới các thư mục lĩnh vực.

## ai/

- `sources/<tên-nguồn>/YYYY-MM-DD.md`: tóm tắt từng số newsletter/nguồn, nguồn thô nằm ở `inbox/<tên-nguồn>/`.
- `knowledge/<khái-niệm>.md`: frontmatter `title, tags, sources, updated`. Trường `sources` và mục Nguồn link về file trong `sources/` bằng wikilink đầy đủ đường dẫn.

## invest/

Mục đích từng thư mục:
- `daily/YYYY/MM/YYYY-MM-DD.md`: nhật ký từng ngày giao dịch, gồm diễn biến thị trường, tin tức, khuyến nghị TCBS, nhận định và quyết định của mình. Đây là nơi ghi đầu tiên; tickers/ và themes/ trỏ ngược về đây.
- `tickers/<MÃ>.md`: mỗi mã cổ phiếu một file, tên viết hoa (vd `GMD.md`). Theo dõi diễn biến, khuyến nghị và quyết định với mã đó theo thời gian.
- `themes/<kebab-case>.md`: chủ đề vĩ mô kéo dài nhiều ngày/tuần (vd `us-section-301.md`). Theo dõi diễn biến và tác động lên thị trường/mã.
- `outlook/YYYY.md`: báo cáo triển vọng/chiến lược cả năm (vd TCBS Outlook 2027), không gắn một ngày giao dịch. Với các báo cáo này, tickers/ và themes/ link về `[[invest/outlook/YYYY|Outlook YYYY]]` thay cho daily, và khuyến nghị ghi dạng `TCBS: <…> (Outlook YYYY, dữ liệu đến YYYY-MM-DD)`.
- `reports/index.md`: bảng danh sách báo cáo phân tích (ngày, mã, tiêu đề, nguồn, link PDF), mới nhất ở dưới.
- `data/market-daily.csv`: mỗi ngày giao dịch một dòng theo đúng header `date,vnindex,change_pct,liquidity_bn,foreign_net_bn,usd_vnd`. `date` dạng YYYY-MM-DD; `liquidity_bn` là giá trị **khớp lệnh trên HoSE** (không gồm thoả thuận), tỷ đồng; `foreign_net_bn` là giá trị ròng của khối ngoại trên HoSE, tỷ đồng, **âm khi bán ròng**; `usd_vnd` là **tỷ giá trung tâm do NHNN niêm yết**.

Quy ước:
- **Khuyến nghị luôn ghi rõ nguồn và ngày**, dạng `TCBS: <khuyến nghị> (YYYY-MM-DD)` hoặc `MBS: <khuyến nghị> (YYYY-MM-DD)`. Viết **tách khỏi quyết định của mình**: quyết định riêng ghi ở dòng/mục riêng `Quyết định của mình: …`, không trộn chung một câu.
- `tickers/` và `themes/` là **file ghi dồn**: chỉ append theo thời gian, mới nhất ở dưới, không sửa hay xoá dòng cũ. Nhận định đổi thì ghi thêm dòng mới.
- **Mỗi dòng** trong tickers/themes link về daily của ngày đó: `[[invest/daily/YYYY/MM/YYYY-MM-DD|YYYY-MM-DD]]`.
- Email TCBS thô để ở `inbox/tcbs/`, không commit (`.gitignore`: `inbox/**/*.eml`).
- Ảnh MBS thô ở `inbox/mbs/` và `inbox/_processed/mbs/` cũng không commit (`.gitignore`: `inbox/**/*.jpg`, `*.jpeg`, `*.png`); PDF thô trong inbox cũng vậy (`inbox/**/*.pdf`); chỉ commit kiến thức đã xử lý trong `invest/`.

### Đầu ra của invest/ là dữ liệu đầu vào cho investary

Note trong `invest/` là nguồn dữ liệu cho dự án [investary](https://github.com/PhucPhan11/investary) (tính năng "Personal notes"; bản local ở `../investary`). Đổi cấu trúc thư mục, tên file hay định dạng heading ở đây có thể làm hỏng việc import bên đó.

- Investary chỉ lấy `daily/**/*.md`, `tickers/*.md`, `themes/*.md`. **Không** lấy `outlook/`, `reports/`, `data/`.
- Định dạng cần giữ:
  - `daily/`: tên file `YYYY-MM-DD.md`, frontmatter có `date:`, mỗi mục là một heading `##`.
  - `tickers/`: tên file là mã cổ phiếu; `tickers/` và `themes/`: mỗi lần ghi là một heading `###` có ngày `YYYY-MM-DD`. Heading không có ngày vẫn được import nhưng mục đó không có ngày.
- Cập nhật sang investary (chạy trong repo investary): `node scripts/import-notes.mjs <đường dẫn second-brain>/invest` để xem trước, thêm `--yes` để copy, rồi bấm **Sync notes** trên trang Notes. File bị xoá ở đây cũng bị xoá bên đó.
- Chi tiết: `docs/phase-6-milestone-3.md` trong repo investary.

#### Báo investary sau mỗi lần cập nhật

Mỗi khi thêm hoặc sửa note trong `invest/daily/`, `invest/tickers/` hay `invest/themes/` (qua skill ingest hoặc sửa tay), sau khi kiểm tra xong thì tạo issue trên `PhucPhan11/investary`. Người dùng đã duyệt sẵn việc này (2026-12-28), không cần hỏi lại.

- Mỗi lần cập nhật chỉ báo **một lần**, không báo theo từng file. Nếu chỉ `outlook/`, `reports/` hay `data/` thay đổi thì không tạo issue, vì investary không import các thư mục đó.
- Tìm issue đang mở:
  `gh issue list -R PhucPhan11/investary --state open --limit 100 --json number,title,url --jq '.[] | select(.title | startswith("Knowledge update from second-brain"))'`
  - Có: `gh issue comment <số> -R PhucPhan11/investary --body-file <file>`.
  - Không có: `gh issue create -R PhucPhan11/investary --title "Knowledge update from second-brain (YYYY-MM-DD)" --body-file <file>`.
- Nội dung (tiếng Anh, file tạm UTF-8 trong scratchpad): nguồn (TCBS, MBS, sửa tay…), các ngày được cập nhật, danh sách file thêm/sửa/xoá trong lần này, và các bước import ở trên.
- Repo investary là **public**: chỉ ghi tên file và ngày. Không trích nội dung note, khuyến nghị, `Quyết định của mình` hay đường dẫn trên máy.
- Báo link issue cho người dùng. Nếu `gh` lỗi thì nói rõ và đưa nội dung issue, không coi như đã tạo.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

Repo-specific (second-brain is mostly notes, not code):
- `graphify update .` only refreshes the 3 scripts (`tools/capture.py`, `.claude/skills/dream/scripts/*`). After adding or editing notes in `ai/`, `invest/`, `notes/` or the root files, the graph is stale for those notes until `/graphify . --update` runs. That re-extracts the changed notes with an LLM and costs tokens.
- Auto-update (approved by the user on 2026-11-27): the Stop hook `.claude/hooks/graphify_stale.py` checks freshness at the end of every turn. If only code changed it runs `graphify update .` itself. If notes changed it blocks the stop once and asks you to launch the `graph-updater` agent (`.claude/agents/graph-updater.md`), which runs `/graphify . --update` with a Sonnet orchestrator and Haiku extraction subagents (failed chunks re-run on Sonnet) instead of the main model, to save cost. When that happens, launch it right away without asking (don't run the skill yourself), report the token cost briefly, and don't commit.
- Use the graph mainly for cross-domain questions, e.g. `graphify query "which tickers are affected by Section 301"`, `graphify path "Planner-Executor Model Routing" "Dreamer Agent"`, `graphify explain "Token Tax"`. For a single known note, just read the note.
- If the graph and a note disagree, the note wins (the graph may be stale). Mention the mismatch.
- Known limitation of the current build: 20 dangling edges, from mismatched code-node IDs between the AST and note extraction.
- Commit `graphify-out/graph.json`, `GRAPH_REPORT.md`, `graph.html`, `manifest.json`, `cost.json`; `graphify-out/cache/` and `graphify-out/.graphify_*` are gitignored.
