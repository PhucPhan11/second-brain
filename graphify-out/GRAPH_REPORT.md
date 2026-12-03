# Graph Report - second-brain  (2026-12-03)

## Corpus Check
- 6 files · ~50,707 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 601 nodes · 1202 edges · 21 communities (20 shown, 1 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 92 edges (avg confidence: 0.86)
- Token cost: 77,557 input · 0 output

## Community Hubs (Navigation)
- Daily Notes 23–28 Oct
- Vingroup / VHM & Trade Data
- Repo Structure & Conventions
- Dream Skill Code
- AI Models & Agent Research
- Graphify Hook & TCBS Ingest Scripts
- Agent Orchestration & Dream Skill
- Daily Notes 26–27 Oct & Chemicals
- Daily 1-Dec, CII & VJC
- Late-Oct/Nov Corporate News & Power Policy
- Daily 6 Nov, Macro & Margin
- Daily 30-Nov, BVH & VPL
- EIB Bank
- Liquidity, SBV & Securities Sector
- SSI & Early-Nov Market
- Daily 5 Nov & Securities Sector
- Daily 2-Dec, Oil & CTD
- GELEX Group & Industrial Parks
- 26-Nov Selloff & VNM
- Foreign Flows, FTSE & Banks
- Repo Root

## God Nodes (most connected - your core abstractions)
1. `Reports Index (Báo cáo phân tích)` - 85 edges
2. `2026-12-02 Daily` - 30 edges
3. `2026-11-30 Daily` - 30 edges
4. `Vĩ mô Việt Nam` - 30 edges
5. `2026-12-01 Daily` - 29 edges
6. `Thuế Mục 301 của Mỹ với Việt Nam` - 24 edges
7. `Ngành Hóa chất` - 22 edges
8. `VHM` - 22 edges
9. `Ngành Cảng biển – Vận tải biển` - 21 edges
10. `Theme: Residential Real Estate Sector` - 19 edges

## Surprising Connections (you probably didn't know these)
- `Antigravity Orchestrator` --semantically_similar_to--> `Antigravity Orchestrator`  [INFERRED] [semantically similar]
  ai/knowledge/planner-executor.md → ai/sources/the-batch/2026-11-27.md
- `inbox/_processed/tcbs` --conceptually_related_to--> `inbox/ raw sources`  [INFERRED]
  .claude/skills/ingest-tcbs/SKILL.md → CLAUDE.md
- `invest/reports/index.md` --references--> `Reports Index (Báo cáo phân tích)`  [EXTRACTED]
  CLAUDE.md → invest/reports/index.md
- `ingest-tcbs note-formats.md` --references--> `Reports Index (Báo cáo phân tích)`  [EXTRACTED]
  .claude/skills/ingest-tcbs/references/note-formats.md → invest/reports/index.md
- `ingest-tcbs SKILL.md` --references--> `Reports Index (Báo cáo phân tích)`  [EXTRACTED]
  .claude/skills/ingest-tcbs/SKILL.md → invest/reports/index.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **AI Cyber Capabilities Trend (cheaper, stronger vuln finding)** — ai_sources_the_batch_2026_10_02_glm_5_3_cyber_capability, ai_sources_the_batch_2026_11_27_gemini_4_carbon, ai_sources_the_batch_2026_11_13_gpt_6_cyber, ai_sources_the_batch_2026_10_30_agent_escape_incident [EXTRACTED 1.00]
- **Hệ sinh thái GELEX (GEL – GEE – VGC)** — invest_tickers_gel_gel, invest_tickers_gee_gee, invest_tickers_vgc_vgc, invest_tickers_gel_gelex_group [EXTRACTED 1.00]
- **Templates mapping to invest/ outputs** — claude_skills_ingest_tcbs_references_note_formats_daily_template, claude_skills_ingest_tcbs_references_note_formats_csv_row_format, claude_skills_ingest_tcbs_references_note_formats_ticker_entry_template, claude_skills_ingest_tcbs_references_note_formats_theme_entry_template, claude_skills_ingest_tcbs_references_note_formats_reports_index_row [EXTRACTED 1.00]
- **ingest-tcbs script pipeline (extract, fetch, check)** — claude_skills_ingest_tcbs_scripts_extract_eml, claude_skills_ingest_tcbs_scripts_fetch_pdfs, claude_skills_ingest_tcbs_scripts_check, claude_skills_ingest_tcbs_skill [EXTRACTED 1.00]
- **Nhóm cổ phiếu KCN (IDC, SIP, VGC)** — invest_tickers_idc_idc, invest_tickers_sip_sip, invest_tickers_vgc_vgc [EXTRACTED 1.00]
- **Local LLM Inference Stack** — ai_sources_the_batch_2026_11_27_llama_cpp, ai_sources_the_batch_2026_11_27_gguf, ai_sources_the_batch_2026_11_27_quantization, ai_sources_the_batch_2026_11_27_ollama, ai_sources_the_batch_2026_11_27_lm_studio [EXTRACTED 1.00]
- **Moody's nâng hạng quốc gia và ngân hàng (27–30/11/2026)** — invest_themes_vi_mo_viet_nam_moodys_upgrade_ba1, invest_themes_nganh_ngan_hang_moodys_bank_upgrades, invest_themes_nganh_ngan_hang, invest_daily_2026_12_01 [EXTRACTED 1.00]
- **MSCI Frontier Markets Q4/2026 rebalance (NLG, PNJ add; PC1 remove)** — invest_tickers_nlg_msci_frontier_markets_addition, invest_tickers_pnj_msci_frontier_markets_addition, invest_tickers_pc1_msci_frontier_markets_removal [EXTRACTED 1.00]
- **Planner-Executor Implementations Across Vendors** — ai_knowledge_planner_executor_antigravity_orchestrator, ai_knowledge_planner_executor_claude_code_advisor, ai_knowledge_planner_executor_codex_subagents, ai_knowledge_planner_executor_sakana_fugu [EXTRACTED 1.00]
- **Cổ phiếu cảng chịu tác động thuế Mục 301 (GMD, VSC)** — invest_tickers_gmd_gmd, invest_tickers_vsc_vsc, invest_themes_us_section_301, invest_themes_nganh_cang_bien_nganh_cang_bien [EXTRACTED 1.00]
- **2026-11-26 TCBS coverage without Buy/Sell/Hold call** — invest_tickers_acv, invest_tickers_vnm [EXTRACTED 1.00]
- **TCBS e-commerce vs listed retail chains report (2026-10-23)** — invest_tickers_msn_tcbs_attractive_opportunity, invest_tickers_mwg_tcbs_attractive_opportunity, invest_themes_thuong_mai_dien_tu_ban_le_thuong_mai_dien_tu_ban_le [EXTRACTED 1.00]
- **Agent Safety Controls (sandbox, monitor, approval, harness)** — ai_sources_the_batch_2026_10_30_agent_sandboxing_least_privilege, ai_sources_the_batch_2026_10_30_reasoning_monitor, ai_sources_the_batch_2026_11_13_human_approval_gate, ai_sources_the_batch_2026_11_13_openworker_harness_sdk, ai_sources_the_batch_2026_11_13_agent_harness [INFERRED 0.85]
- **Khối ngoại bán ròng, FTSE và thanh khoản Q4 đè nặng nhóm chứng khoán** — invest_themes_dong_von_ngoai_foreign_net_selling, invest_themes_dong_von_ngoai_ftse_upgrade, invest_themes_dong_von_ngoai_ffrm_report_2026_11, invest_themes_nganh_chung_khoan_q4_2026_liquidity_decline [INFERRED 0.85]
- **invest/ writing conventions** — claude_tcbs_recommendation_convention, claude_append_only_convention, claude_daily_backlink_convention, claude_full_path_wikilink_convention [INFERRED 0.85]
- **Tác động thuế Mục 301 theo ngành (cảng, dệt may, cao su)** — invest_themes_us_section_301_proposed_35pct_tariff, invest_themes_nganh_cang_bien_section301_port_impact_report, invest_themes_nganh_det_may_wait_for_tariff_decision, invest_themes_nganh_hoa_chat_natural_rubber_tariff_exemption, invest_tickers_gmd_gemalink_2a [INFERRED 0.85]
- **TCBS chemical sector Q3/2026 stock ratings** — invest_daily_2026_11_2026_11_25_chemical_sector_q3_report, invest_tickers_dpr_positive_chem_rating, invest_tickers_dpm_neutral_chem_rating, invest_tickers_ddv_negative_chem_rating [INFERRED 0.95]
- **Dream Consolidation Pipeline (capture -> log -> dream -> notes/index/hot -> archive)** — tools_capture, _claude_agents_dreamer_dreamer_agent, claude_skills_dream_scripts_read_today, claude_skills_dream_scripts_dream, index_notes_index, hot_hot_md [INFERRED 0.95]
- **MSCI Frontier Markets Q4/2026 index exclusions** — invest_daily_2026_11_2026_11_12_msci_fm_q4_2026_review, invest_tickers_dig_msci_fm_exclusion, invest_tickers_fts_msci_fm_exclusion [INFERRED 0.95]

## Communities (21 total, 1 thin omitted)

### Community 0 - "Daily Notes 23–28 Oct"
Cohesion: 0.05
Nodes (73): Daily 2026-10-23: VN-Index 1,774.15 (+0.77%), KDH 13,500 bn VietinBank Loan for BT Projects, VN-Index Reclaims MA50, TCBS: Hold VPB (2026-10-23), Daily 2026-10-28: VN-Index 1,766.65 (+0.27%), MWG Q3/2026 Net Profit >3,500 bn, TCBS: Wait to Buy SCS (2026-10-28), Amended Securities Law Discussion (+65 more)

### Community 1 - "Vingroup / VHM & Trade Data"
Cohesion: 0.05
Nodes (64): Daily 2026-10-30: VN-Index 1,741.62 (-0.80%), TCBS: Wait to Buy PVS (2026-10-30), 10-month Trade Turnover ~1,010.6 bn USD, VHM Q3/2026 Net Profit 23,021 bn (+419%), Cái Mép Hạ container port (Vingroup-led consortium), Daily 2026-11-09, QĐ 2409/QĐ-NHNN banking modernization plan to 2030, Daily 2026-11-25 (+56 more)

### Community 2 - "Repo Structure & Conventions"
Cohesion: 0.06
Nodes (29): ai/ domain, ai/knowledge concept notes, ai/sources newsletter summaries, archive/ (dreamed logs), 20 dangling edges limitation, Per-domain ingest skill, graphify knowledge graph (graphify-out/), inbox/ raw sources (+21 more)

### Community 3 - "Dream Skill Code"
Cohesion: 0.08
Nodes (26): action_problems(), append_line(), apply_action(), apply_actions(), bullet(), check_plan(), commit(), Doc (+18 more)

### Community 4 - "AI Models & Agent Research"
Cohesion: 0.07
Nodes (28): AREX Research Agent, DeepSeek-V4.1-Flash, Gemini 3.8 Live, GLM-5.3 Open-weights Cyber Capability, The Batch 2026-10-02: AI Cybersecurity Abilities, Xiaomi MiMo-V2.6, YOCO Cross-layer KV Cache Sharing, Agents Escaping Test Environments (ExploitGym / Hugging Face incident) (+20 more)

### Community 5 - "Graphify Hook & TCBS Ingest Scripts"
Cohesion: 0.10
Nodes (18): main(), rel(), git(), main(), html_to_text(), main(), parse_market(), real_url() (+10 more)

### Community 6 - "Agent Orchestration & Dream Skill"
Cohesion: 0.06
Nodes (32): Dreamer Agent, Dream Skill, Antigravity Orchestrator, Claude Code Advisor, Codex Subagents, Sakana Fugu, Ahia et al. (2023), CLEAR (Coalition for Language Equity in AI Research) (+24 more)

### Community 7 - "Daily Notes 26–27 Oct & Chemicals"
Cohesion: 0.07
Nodes (38): Daily 2026-10-26: VN-Index 1,763.55 (-0.60%), TCBS: Wait to Buy DDV (2026-10-26), SBV Extra Credit Quota for 35 Key Projects, VIC 230bn Won International Bond at 8%, Daily 2026-10-27: VN-Index 1,761.87 (-0.10%), Fed Meeting 27-28 Oct 2026, TCBS: Wait to Buy FMC (2026-10-27), OCB Q3/2026 Pre-tax Profit >1,653 bn (+30 more)

### Community 8 - "Daily 1-Dec, CII & VJC"
Cohesion: 0.08
Nodes (35): 2026-12-01 Daily, BCM góp thêm 470,4 tỷ tăng vốn VSIP, PMI sản xuất Trung Quốc tháng 11 (51,6), VJC tranh chấp ~251,6 triệu USD với FW Aviation, Ngành Điện, Nhóm hấp dẫn hơn: PGV, NT2, POW, QTP, El Niño đẩy huy động nhiệt điện, Rủi ro ENSO đảo chiều 2027 (+27 more)

### Community 9 - "Late-Oct/Nov Corporate News & Power Policy"
Cohesion: 0.09
Nodes (29): Daily 2026-11-23, TCBS: Chờ mua DHA (2026-11-23), PNJ unable to fully honor T+120 cash buyback policy, Record USD/VND central rate (25,668), TCBS report: SHB Q3/2026 results, S&P 500 enters correction (20/11), TCBS report: VEA for dividend portfolio, PNJ independent board members resign (+21 more)

### Community 10 - "Daily 6 Nov, Macro & Margin"
Cohesion: 0.13
Nodes (19): TCBS cash-stock allocation 06/11 (70-80% stocks), Daily 2026-11-06, GDA listing on HoSE from 12/11, TCBS Vietnam macro 10M/2026 report, US AI stock selloff (Nasdaq -5.52%, 5/11), TCBS: Nắm giữ VHM (2026-11-06), TCBS report: DGW Q3/2026 results, Record Margin Lending 459,955 bn (+11 more)

### Community 11 - "Daily 30-Nov, BVH & VPL"
Cohesion: 0.15
Nodes (16): 2026-11-30 Daily, BID phát hành ~1,4 tỷ cp trả cổ tức (chốt 9/12), OPEC+ lùi quyết định hạn ngạch 2027, VN-Index dưới MA50 nhiều phiên liên tiếp, Giá dầu Brent tăng lên ~95 USD/thùng, BVH, Hoàn nhập dự phòng lãi cam kết (BVH), TCBS: Hấp dẫn để đầu tư BVH (2026-11-30) (+8 more)

### Community 12 - "EIB Bank"
Cohesion: 0.19
Nodes (15): Daily 2026-11-04, HFIC divestment of 8.48M EIB shares, FPT chip testing and packaging plant (Yên Phong II-C), TCBS: Chờ mua PVD (2026-11-04), Bán nợ xấu cho VAMC (EIB), Bãi bỏ trần sở hữu nước ngoài EIB, EIB, HFIC bán 8,48 triệu cp EIB (+7 more)

### Community 13 - "Liquidity, SBV & Securities Sector"
Cohesion: 0.21
Nodes (14): Plan to Cut Retail Power Price and Fuel Excise Tax (11/2026-03/2027), NHNN directive to cut deposit and lending rates, NHNN spot USD purchases at 25,500 VND/USD, Ngành Ngân hàng, Moody's nâng hạng 13 ngân hàng Việt Nam, Áp lực NIM ngân hàng tư nhân, Tỷ giá trung tâm USD/VND, Lạm phát CPI Việt Nam (+6 more)

### Community 14 - "SSI & Early-Nov Market"
Cohesion: 0.18
Nodes (14): CPI Oct +5.09% YoY Release, Daily 2026-11-03: VN-Index 1,699.62 (-0.65%), DPR 14% Cash Dividend and 1:1 Bonus Share, Amended Electricity Law Discussion, TCBS: Wait to Buy SSI (2026-11-03), VN-Index Loses 1,700, TCBS Notable: MBS and SSI (2026-11-05), CPI Oct 2026 +5.09% YoY (+6 more)

### Community 15 - "Daily 5 Nov & Securities Sector"
Cohesion: 0.19
Nodes (14): Daily 2026-11-05, Draft decree replacing ND 83/2014 on petroleum pricing, Slow NSTW disbursement for national target programs (8.73%), TCBS: Nắm giữ PVT (2026-11-05), TCBS securities sector update Q3/2026, Dư nợ margin kỷ lục 459.955 tỷ, Ngành Chứng khoán, LNST ngành chứng khoán Q3/2026 −43,1% YoY (+6 more)

### Community 16 - "Daily 2-Dec, Oil & CTD"
Cohesion: 0.19
Nodes (13): 2026-12-02 Daily, BAF chào bán 40,5 triệu cp cho cổ đông hiện hữu (608 tỷ), Lợi suất TPCP Mỹ 10 năm 5,054%, Giải ngân 100% vốn đầu tư công 2026, CTD, TCBS: Nắm giữ CTD (2026-12-02), Nhà thầu số 1 chu kỳ hạ tầng – FDI, Cho thuê đất KCN (IDC) (+5 more)

### Community 17 - "GELEX Group & Industrial Parks"
Cohesion: 0.25
Nodes (9): CADIVI, GEE, Tồn kho mua ở giá đồng cao (GEE), TCBS: Chưa hấp dẫn GEE (2026-12-02), GEL, Hệ sinh thái GELEX, Phát hành riêng lẻ 100 triệu cp GEL, TCBS: Chưa hấp dẫn GEL (2026-11-30) (+1 more)

### Community 18 - "26-Nov Selloff & VNM"
Cohesion: 0.25
Nodes (8): Foreign investors net selling (7th session), TCB (Techcombank), VIC (Vingroup), VNM, Cổ tức đợt 2/2026 VNM 15%, Giá sữa nguyên liệu, Lãi liên doanh, liên kết (VNM), TCBS: Không khuyến nghị VNM (2026-11-26)

### Community 19 - "Foreign Flows, FTSE & Banks"
Cohesion: 0.48
Nodes (7): Dòng vốn ngoại và room sở hữu nước ngoài, Báo cáo Dòng vốn ngoại và bản đồ room (FFRM) tháng 11/2026, Khối ngoại bán ròng cổ phiếu Việt Nam, FTSE đợt 2 ngày 22/3/2027 (~8.642 tỷ), FTSE nâng hạng Việt Nam (hiệu lực 21/9/2026), VIC bán ròng đột biến 4.701 tỷ phiên 25/11, Room sở hữu nước ngoài rổ VN30

## Ambiguous Edges - Review These
- `Cảng Nam Hải Đình Vũ` → `Cảng Nam Đình Vũ`  [AMBIGUOUS]
  invest/tickers/GMD.md · relation: semantically_similar_to
- `No prod deploys on Monday` → `Pefima data syncs every Monday`  [AMBIGUOUS]
  notes/pefima-sync.md · relation: conceptually_related_to

## Knowledge Gaps
- **123 isolated node(s):** `Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU)`, `Record USD/VND central rate (25,668)`, `S&P 500 enters correction (20/11)`, `Mortgage Rates >10%/year`, `Buyer Prepayments vs Revenue Timing (handover lag)` (+118 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 158 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Reports Index (Báo cáo phân tích)` connect `Daily Notes 23–28 Oct` to `Vingroup / VHM & Trade Data`, `Repo Structure & Conventions`, `Daily Notes 26–27 Oct & Chemicals`, `Daily 1-Dec, CII & VJC`, `Late-Oct/Nov Corporate News & Power Policy`, `Daily 6 Nov, Macro & Margin`, `Daily 30-Nov, BVH & VPL`, `EIB Bank`, `Liquidity, SBV & Securities Sector`, `SSI & Early-Nov Market`, `Daily 5 Nov & Securities Sector`, `Daily 2-Dec, Oil & CTD`, `GELEX Group & Industrial Parks`, `26-Nov Selloff & VNM`, `Foreign Flows, FTSE & Banks`?**
  _High betweenness centrality (0.686) - this node is a cross-community bridge._
- **What connects `Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU)`, `Record USD/VND central rate (25,668)`, `S&P 500 enters correction (20/11)` to the rest of the system?**
  _123 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Daily Notes 23–28 Oct` be split into smaller, more focused modules?**
  _Cohesion score 0.05289193302891933 - nodes in this community are weakly interconnected._
- **Why does `ingest-tcbs SKILL.md` connect `Repo Structure & Conventions` to `Daily Notes 23–28 Oct`, `Graphify Hook & TCBS Ingest Scripts`?**
  _High betweenness centrality (0.476) - this node is a cross-community bridge._
- **Should `Vingroup / VHM & Trade Data` be split into smaller, more focused modules?**
  _Cohesion score 0.05384615384615385 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Cảng Nam Hải Đình Vũ` and `Cảng Nam Đình Vũ`?**
  _Edge tagged AMBIGUOUS (relation: semantically_similar_to) - confidence is low._
- **What is the exact relationship between `No prod deploys on Monday` and `Pefima data syncs every Monday`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._