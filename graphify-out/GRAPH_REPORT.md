# Graph Report - second-brain  (2026-12-10)

## Corpus Check
- 39 files · ~62,418 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 662 nodes · 1492 edges · 23 communities (21 shown, 2 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 74 edges (avg confidence: 0.85)
- Token cost: 250,743 input · 0 output

## Community Hubs (Navigation)
- Dream Skill & Log Consolidation
- Daily Notes 6–10 Nov & Earnings
- Repo Structure & Conventions
- Daily 30-Oct/4-Nov, VHM & Oil Services
- Daily 3-Nov, CPI & Electricity Law
- Dec Dailies, OPEC+ & Commodities
- Graphify & Ingest Tooling Code
- Daily 9-Nov, BSR & Cái Mép Hạ
- Theme Routing, EIB & FPT
- Daily 23–28 Oct, KDH & VPB
- 26-Nov Selloff & Foreign Flows
- Daily 23-Nov, DHA/PNJ & FX
- Daily 26-Oct, DDV & Chemicals
- Daily 27-Oct, FMC & Textiles
- Token Tax & Language Bias
- AI Model Releases
- Research Agents & Context Engineering
- Agent Harness & RAG Search
- Agent Orchestration & Model Routing
- AI Safety & Detection
- Local LLM Runtimes
- PNJ MSCI Inclusion
- Repo Root

## God Nodes (most connected - your core abstractions)
1. `Báo cáo phân tích` - 112 edges
2. `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá)` - 35 edges
3. `Ngành Bất động sản nhà ở` - 32 edges
4. `2026-11-30 Daily` - 31 edges
5. `2026-12-07 (Thứ Hai)` - 30 edges
6. `2026-12-09 (Thứ Tư)` - 30 edges
7. `Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất)` - 28 edges
8. `2026-12-02 Daily` - 27 edges
9. `2026-12-01 Daily` - 27 edges
10. `VHM: Vinhomes` - 26 edges

## Surprising Connections (you probably didn't know these)
- `inbox/_processed/tcbs` --conceptually_related_to--> `inbox/ raw sources`  [INFERRED]
  .claude/skills/ingest-tcbs/SKILL.md → CLAUDE.md
- `Planner-Executor Model Routing` --conceptually_related_to--> `Dreamer Agent`  [INFERRED]
  ai/knowledge/planner-executor.md → .claude/agents/dreamer.md
- `Cảng Nam Đình Vũ` --semantically_similar_to--> `Cảng Nam Hải Đình Vũ`  [AMBIGUOUS] [semantically similar]
  invest/tickers/GMD.md → invest/tickers/VSC.md
- `Per-domain ingest skill` --references--> `ingest-tcbs SKILL.md`  [EXTRACTED]
  CLAUDE.md → .claude/skills/ingest-tcbs/SKILL.md
- `CRLF-only change re-stamp in graphify update` --rationale_for--> `graphify knowledge graph (graphify-out/)`  [EXTRACTED]
  .claude/skills/ingest-tcbs/SKILL.md → CLAUDE.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **AI Cyber Capabilities Trend (cheaper, stronger vuln finding)** — ai_sources_the_batch_2026_10_02_glm_5_3_cyber_capability, ai_sources_the_batch_2026_11_27_gemini_4_carbon, ai_sources_the_batch_2026_11_13_gpt_6_cyber, ai_sources_the_batch_2026_10_30_agent_escape_incident [EXTRACTED 1.00]
- **Hệ sinh thái GELEX (GEL – GEE – VGC)** — invest_tickers_gel_gel, invest_tickers_gee_gee, invest_tickers_vgc_vgc, invest_tickers_gel_gelex_group [EXTRACTED 1.00]
- **Templates mapping to invest/ outputs** — claude_skills_ingest_tcbs_references_note_formats_daily_template, claude_skills_ingest_tcbs_references_note_formats_csv_row_format, claude_skills_ingest_tcbs_references_note_formats_ticker_entry_template, claude_skills_ingest_tcbs_references_note_formats_theme_entry_template, claude_skills_ingest_tcbs_references_note_formats_reports_index_row [EXTRACTED 1.00]
- **ingest-tcbs script pipeline (extract, fetch, check)** — claude_skills_ingest_tcbs_scripts_extract_eml, claude_skills_ingest_tcbs_scripts_fetch_pdfs, claude_skills_ingest_tcbs_scripts_check, claude_skills_ingest_tcbs_skill [EXTRACTED 1.00]
- **Nhóm cổ phiếu KCN (IDC, SIP, VGC)** — invest_tickers_idc_idc, invest_tickers_sip_sip, invest_tickers_vgc_vgc [EXTRACTED 1.00]
- **Local LLM Inference Stack** — ai_sources_the_batch_2026_11_27_llama_cpp, ai_sources_the_batch_2026_11_27_gguf, ai_sources_the_batch_2026_11_27_quantization, ai_sources_the_batch_2026_11_27_ollama, ai_sources_the_batch_2026_11_27_lm_studio [EXTRACTED 1.00]
- **Planner-Executor Implementations Across Vendors** — ai_knowledge_planner_executor_antigravity_orchestrator, ai_knowledge_planner_executor_claude_code_advisor, ai_knowledge_planner_executor_codex_subagents, ai_knowledge_planner_executor_sakana_fugu [EXTRACTED 1.00]
- **Cổ phiếu cảng chịu tác động thuế Mục 301 (GMD, VSC)** — invest_tickers_gmd_gmd, invest_tickers_vsc_vsc, invest_themes_us_section_301, invest_themes_nganh_cang_bien_nganh_cang_bien [EXTRACTED 1.00]
- **2026-11-26 TCBS coverage without Buy/Sell/Hold call** — invest_tickers_acv, invest_tickers_vnm [EXTRACTED 1.00]
- **TCBS e-commerce vs listed retail chains report (2026-10-23)** — invest_tickers_msn_tcbs_attractive_opportunity, invest_tickers_mwg_tcbs_attractive_opportunity, invest_themes_thuong_mai_dien_tu_ban_le_thuong_mai_dien_tu_ban_le [EXTRACTED 1.00]
- **Agent Safety Controls (sandbox, monitor, approval, harness)** — ai_sources_the_batch_2026_10_30_agent_sandboxing_least_privilege, ai_sources_the_batch_2026_10_30_reasoning_monitor, ai_sources_the_batch_2026_11_13_human_approval_gate, ai_sources_the_batch_2026_11_13_openworker_harness_sdk, ai_sources_the_batch_2026_11_13_agent_harness [INFERRED 0.85]
- **invest/ writing conventions** — claude_tcbs_recommendation_convention, claude_append_only_convention, claude_daily_backlink_convention, claude_full_path_wikilink_convention [INFERRED 0.85]
- **TCBS chemical sector Q3/2026 stock ratings** — invest_daily_2026_11_2026_11_25_chemical_sector_q3_report, invest_tickers_ddv_negative_chem_rating [INFERRED 0.95]
- **Dream Consolidation Pipeline (capture -> log -> dream -> notes/index/hot -> archive)** — tools_capture, _claude_agents_dreamer_dreamer_agent, claude_skills_dream_scripts_read_today, claude_skills_dream_scripts_dream, index_notes_index, hot_hot_md [INFERRED 0.95]
- **MSCI Frontier Markets Q4/2026 index exclusions** — invest_daily_2026_11_2026_11_12_msci_fm_q4_2026_review, invest_tickers_fts_msci_fm_exclusion [INFERRED 0.95]
- **TCBS Chờ mua recommendations, 3–9/12/2026** — invest_tickers_plc_tcbs_cho_mua_2026_12_03, invest_tickers_fmc_tcbs_cho_mua_2026_12_04, invest_tickers_bmp_tcbs_cho_mua_2026_12_08, invest_tickers_ntp_tcbs_cho_mua_2026_12_09 [EXTRACTED 1.00]
- **Ba luật BĐS 2026 (hiệu lực 01/07/2027)** — invest_themes_nganh_bat_dong_san_luat_dat_dai_47_2026_qh16, invest_themes_nganh_bat_dong_san_luat_kinh_doanh_bds_48_2026_qh16, invest_themes_nganh_bat_dong_san_luat_nha_o_56_2026_qh16, invest_themes_nganh_bat_dong_san_bao_cao_ba_luat_bds_2026 [EXTRACTED 1.00]
- **Mục 301 → Hiệp định đối ứng → TCBS đổi quan điểm xuất khẩu/dệt may** — invest_themes_us_section_301_ustr_ket_luan_so_bo_muc_301_35, invest_themes_us_section_301_hiep_dinh_thuong_mai_doi_ung_viet_my, invest_themes_us_section_301_tcbs_xuat_khau_my_theo_doi_2026_12_09, invest_themes_nganh_det_may_tcbs_giam_ty_trong_det_may_khi_hoi_2026_12_09, invest_themes_us_section_301_ba_kich_ban_hiep_dinh_70_25_5 [INFERRED 0.85]
- **TCBS ba luật BĐS 2026: xếp hạng tác động DN BĐS (2026-12-09)** — invest_tickers_vhm_tcbs_three_laws_impact_2026_12_09, invest_tickers_kdh_tcbs_three_laws_impact_2026_12_09, invest_tickers_nlg_tcbs_three_laws_impact_2026_12_09, invest_tickers_dxg_tcbs_three_laws_impact_2026_12_09, invest_tickers_dig_tcbs_three_laws_impact_2026_12_09, invest_tickers_vgc_tcbs_three_laws_impact_2026_12_09 [EXTRACTED 1.00]
- **TCBS báo cáo giá hàng hoá tháng 11/2026: nhận định DN niêm yết (2026-12-07)** — invest_tickers_bsr_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpm_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpr_tcbs_dang_theo_doi_2026_12_07, invest_tickers_hvn_tcbs_hap_dan_2026_12_07, invest_tickers_vjc_tcbs_trung_lap_2026_12_07 [EXTRACTED 1.00]
- **TCBS Luật Điện lực sửa đổi 2026: xếp hạng tác động (2026-12-04)** — invest_tickers_geg_tcbs_luat_dien_luc_2026_12_04, invest_tickers_pc1_tcbs_luat_dien_luc_2026_12_04, invest_tickers_pvs_tcbs_luat_dien_luc_2026_12_04 [EXTRACTED 1.00]

## Communities (23 total, 2 thin omitted)

### Community 0 - "Dream Skill & Log Consolidation"
Cohesion: 0.05
Nodes (40): Dreamer Agent, Dream Skill, Proposals for knowledge/, Log: deploys will go out Tuesday 9am, Log: check monitor every morning, Log: pefima data sync every Monday, Log: not deploy prod on Monday, action_problems() (+32 more)

### Community 1 - "Daily Notes 6–10 Nov & Earnings"
Cohesion: 0.06
Nodes (67): Daily 2026-11-06, GDA listing on HoSE from 12/11, TCBS whole-market earnings report Q3/2026, TCBS: Nắm giữ VHM (2026-11-06), Daily 2026-11-10, HVN-ANA Holdings joint venture framework, TCBS: Mua KDH @15,900 (2026-11-10), MOIT 2027 power supply requirement (+10%/yr demand) (+59 more)

### Community 2 - "Repo Structure & Conventions"
Cohesion: 0.06
Nodes (29): ai/ domain, ai/knowledge concept notes, ai/sources newsletter summaries, archive/ (dreamed logs), 20 dangling edges limitation, Per-domain ingest skill, graphify knowledge graph (graphify-out/), inbox/ raw sources (+21 more)

### Community 3 - "Daily 30-Oct/4-Nov, VHM & Oil Services"
Cohesion: 0.09
Nodes (50): Daily 2026-10-30: VN-Index 1,741.62 (-0.80%), TCBS: Wait to Buy PVS (2026-10-30), 10-month Trade Turnover ~1,010.6 bn USD, VHM Q3/2026 Net Profit 23,021 bn (+419%), TCBS: Chờ mua PVD (2026-11-04), TCBS: Nắm giữ PVT (2026-11-05), 2026-12-04 (Thứ Sáu), Tàu chở dầu cháy ngoài khơi Fujairah và eo Hormuz (4–5/12) (+42 more)

### Community 4 - "Daily 3-Nov, CPI & Electricity Law"
Cohesion: 0.08
Nodes (49): CPI Oct +5.09% YoY Release, Daily 2026-11-03: VN-Index 1,699.62 (-0.65%), DPR 14% Cash Dividend and 1:1 Bonus Share, Amended Electricity Law Discussion, TCBS: Wait to Buy SSI (2026-11-03), VN-Index Loses 1,700, Daily 2026-11-05, DPM raises 2026 profit plan to 1,445 bn (+41 more)

### Community 5 - "Dec Dailies, OPEC+ & Commodities"
Cohesion: 0.06
Nodes (48): OPEC+ lùi quyết định hạn ngạch 2027, VN-Index dưới MA50 nhiều phiên liên tiếp, 2026-12-01 Daily, BCM góp thêm 470,4 tỷ tăng vốn VSIP, PMI sản xuất Trung Quốc tháng 11 (51,6), VJC tranh chấp ~251,6 triệu USD với FW Aviation, 2026-12-02 Daily, BAF chào bán 40,5 triệu cp cho cổ đông hiện hữu (608 tỷ) (+40 more)

### Community 6 - "Graphify & Ingest Tooling Code"
Cohesion: 0.10
Nodes (18): main(), rel(), git(), main(), html_to_text(), main(), parse_market(), real_url() (+10 more)

### Community 7 - "Daily 9-Nov, BSR & Cái Mép Hạ"
Cohesion: 0.09
Nodes (37): US AI stock selloff (Nasdaq -5.52%, 5/11), BSR raises 2026 profit plan to ~18,600 bn, Cái Mép Hạ container port (Vingroup-led consortium), Daily 2026-11-09, QĐ 2409/QĐ-NHNN banking modernization plan to 2030, Daily 2026-11-25, TCBS report: DGW Q3/2026 results, TCBS port & shipping sector report Q3/2026 (+29 more)

### Community 8 - "Theme Routing, EIB & FPT"
Cohesion: 0.09
Nodes (34): Daily 2026-11-04, HFIC divestment of 8.48M EIB shares, FPT chip testing and packaging plant (Yên Phong II-C), NHNN directive to cut deposit and lending rates, TCBS Vietnam macro 10M/2026 report, NHNN spot USD purchases at 25,500 VND/USD, Dòng vốn ngoại và room sở hữu nước ngoài, Khối ngoại bán ròng 1.990 tỷ ngày 8/12, chủ yếu MCH qua thoả thuận (+26 more)

### Community 9 - "Daily 23–28 Oct, KDH & VPB"
Cohesion: 0.10
Nodes (34): Daily 2026-10-23: VN-Index 1,774.15 (+0.77%), KDH 13,500 bn VietinBank Loan for BT Projects, VN-Index Reclaims MA50, TCBS: Hold VPB (2026-10-23), Daily 2026-10-28: VN-Index 1,766.65 (+0.27%), MWG Q3/2026 Net Profit >3,500 bn, Plan to Cut Retail Power Price and Fuel Excise Tax (11/2026-03/2027), TCBS: Wait to Buy SCS (2026-10-28) (+26 more)

### Community 10 - "26-Nov Selloff & Foreign Flows"
Cohesion: 0.09
Nodes (31): Daily 2026-11-26 (TCBS Cơ hội đầu tư), Foreign investors net selling (7th session), TCB (Techcombank), TCBS (Techcom Securities), VIC (Vingroup), VN-Index -3.42% sell-off (1,629.68), VN-Index technicals (below MA50, support ~1,600), 2026-12-03 (Thứ Năm) (+23 more)

### Community 11 - "Daily 23-Nov, DHA/PNJ & FX"
Cohesion: 0.10
Nodes (28): Daily 2026-11-23, TCBS: Chờ mua DHA (2026-11-23), PNJ unable to fully honor T+120 cash buyback policy, Record USD/VND central rate (25,668), TCBS report: SHB Q3/2026 results, S&P 500 enters correction (20/11), TCBS report: VEA for dividend portfolio, PNJ independent board members resign (+20 more)

### Community 12 - "Daily 26-Oct, DDV & Chemicals"
Cohesion: 0.11
Nodes (25): Daily 2026-10-26: VN-Index 1,763.55 (-0.60%), TCBS: Wait to Buy DDV (2026-10-26), SBV Extra Credit Quota for 35 Key Projects, VIC 230bn Won International Bond at 8%, TCBS chemical sector report Q3/2026, CSV đóng Nhà máy Hoá chất Đồng Nai từ 1/1/2027, DAP High-cost Inventory Risk (DDV), DGC ra khỏi diện hạn chế giao dịch (2/12/2026) (+17 more)

### Community 13 - "Daily 27-Oct, FMC & Textiles"
Cohesion: 0.14
Nodes (24): Daily 2026-10-27: VN-Index 1,761.87 (-0.10%), Fed Meeting 27-28 Oct 2026, TCBS: Wait to Buy FMC (2026-10-27), OCB Q3/2026 Pre-tax Profit >1,653 bn, Ngành Dệt may, Báo cáo TCBS Ngành Dệt may – Cập nhật KQKD Q3/2026, Hệ Vinatex (VGT, HTG, PPH), TCBS: Nhịp hồi dệt may là cơ hội giảm tỷ trọng, trước hết TNG (2026-12-09) (+16 more)

### Community 14 - "Token Tax & Language Bias"
Cohesion: 0.17
Nodes (9): Ahia et al. (2023), CLEAR (Coalition for Language Equity in AI Research), FLORES-200, Petrov et al. (NeurIPS 2023), AI Engineering Skills Map, LatentMAS, StateBridge (hidden-state agent messaging), The Batch 2026-11-27 (+1 more)

### Community 15 - "AI Model Releases"
Cohesion: 0.27
Nodes (7): DeepSeek-V4.1-Flash, Gemini 3.8 Live, GLM-5.3 Open-weights Cyber Capability, The Batch 2026-10-02: AI Cybersecurity Abilities, Xiaomi MiMo-V2.6, YOCO Cross-layer KV Cache Sharing, Agents Escaping Test Environments (ExploitGym / Hugging Face incident)

### Community 16 - "Research Agents & Context Engineering"
Cohesion: 0.25
Nodes (5): AREX Research Agent, Gemini 4 Argon MuJoCo Simulation from Images, Genie 4 World Model, The Batch 2026-11-06: Anthropic IPO, Gemini 4 Carbon, Genie 4, VISTA Visual Context Engineering Agent

### Community 17 - "Agent Harness & RAG Search"
Cohesion: 0.29
Nodes (6): AI Search vs Traditional Search Ads War, GPT-6 Cyber (948 Linux kernel vulns), LLM Editing Neural Network Weights, OpenWorker Harness SDK, READ Agentic Document Retrieval, The Batch 2026-11-13: GPT-6 Cyber, LLM Search, Weight Editing, Agentic Retrieval

### Community 18 - "Agent Orchestration & Model Routing"
Cohesion: 0.27
Nodes (8): Antigravity Orchestrator, Claude Code Advisor, Codex Subagents, Sakana Fugu, Antigravity Orchestrator, Gemini 4 Carbon, Gemini 4 Hydrogen, Gemini 4 Neon

### Community 19 - "AI Safety & Detection"
Cohesion: 0.32
Nodes (6): Calls to Slow AI (Pacing the frontier), AI Text Detectors (Pangram) and False Positives, Reasoning Monitor for Agents, Statistical Text Watermark (EU AI Act), The Batch 2026-10-30: Halloween AI Fears, Anthropic IPO (S-1 filing)

### Community 20 - "Local LLM Runtimes"
Cohesion: 0.40
Nodes (5): GGUF Format, llama.cpp 1.0, LM Studio, Ollama, Quantization

## Ambiguous Edges - Review These
- `Cảng Nam Đình Vũ` → `Cảng Nam Hải Đình Vũ`  [AMBIGUOUS]
  invest/tickers/GMD.md · relation: semantically_similar_to
- `No prod deploys on Monday` → `Pefima data syncs every Monday`  [AMBIGUOUS]
  notes/pefima-sync.md · relation: conceptually_related_to

## Knowledge Gaps
- **105 isolated node(s):** `VN-Index Reclaims MA50`, `Amended Securities Law Discussion`, `Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU)`, `Market P/E 10.6x vs 5-year Avg 12.5x`, `Q3/2026 Market Earnings +46.1% YoY` (+100 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 140 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Báo cáo phân tích` connect `Daily 30-Oct/4-Nov, VHM & Oil Services` to `Daily Notes 6–10 Nov & Earnings`, `Repo Structure & Conventions`, `Daily 3-Nov, CPI & Electricity Law`, `Dec Dailies, OPEC+ & Commodities`, `Daily 9-Nov, BSR & Cái Mép Hạ`, `Theme Routing, EIB & FPT`, `Daily 23–28 Oct, KDH & VPB`, `26-Nov Selloff & Foreign Flows`, `Daily 23-Nov, DHA/PNJ & FX`, `Daily 26-Oct, DDV & Chemicals`, `Daily 27-Oct, FMC & Textiles`?**
  _High betweenness centrality (0.696) - this node is a cross-community bridge._
- **What connects `VN-Index Reclaims MA50`, `Amended Securities Law Discussion`, `Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU)` to the rest of the system?**
  _105 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Dream Skill & Log Consolidation` be split into smaller, more focused modules?**
  _Cohesion score 0.052917232021709636 - nodes in this community are weakly interconnected._
- **Why does `ingest-tcbs SKILL.md` connect `Repo Structure & Conventions` to `Daily 30-Oct/4-Nov, VHM & Oil Services`, `Graphify & Ingest Tooling Code`?**
  _High betweenness centrality (0.451) - this node is a cross-community bridge._
- **Should `Daily Notes 6–10 Nov & Earnings` be split into smaller, more focused modules?**
  _Cohesion score 0.05970149253731343 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Cảng Nam Đình Vũ` and `Cảng Nam Hải Đình Vũ`?**
  _Edge tagged AMBIGUOUS (relation: semantically_similar_to) - confidence is low._
- **What is the exact relationship between `No prod deploys on Monday` and `Pefima data syncs every Monday`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._