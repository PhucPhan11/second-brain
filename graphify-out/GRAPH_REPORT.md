# Graph Report - second-brain  (2026-12-03)

## Corpus Check
- 33 files · ~47,133 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 556 nodes · 1093 edges · 23 communities (22 shown, 1 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 89 edges (avg confidence: 0.86)
- Token cost: 208,474 input · 0 output

## Community Hubs (Navigation)
- Late-Oct/Nov Corporate News & Power Policy
- Dream & Graphify Tooling Code
- AI Models & Agent Research
- Agent Orchestration & Dream Skill
- Repo Structure & Conventions
- Daily Notes 23–28 Oct
- Daily Notes 26–27 Oct & Chemicals
- Daily Notes 5–6 Nov & Macro
- GELEX Group & Industrial Parks
- Vingroup / VHM & Trade Data
- Ports & Shipping Sector
- EIB Bank
- Daily 2-Dec, Oil & CTD
- Daily 1-Dec, CII & VJC
- Textiles & Section 301 Tariffs
- Daily 30-Nov, BVH & VPL
- Liquidity, SBV & Securities Sector
- 26-Nov Selloff & VNM
- Power Sector & El Niño
- SSI & Early-Nov Market
- Foreign Flows, FTSE & Banks
- GMD, Gemalink & Deep-sea Ports
- Repo Root

## God Nodes (most connected - your core abstractions)
1. `Reports Index (Báo cáo phân tích)` - 82 edges
2. `2026-11-30 Daily` - 30 edges
3. `2026-12-02 Daily` - 30 edges
4. `2026-12-01 Daily` - 29 edges
5. `Vĩ mô Việt Nam` - 28 edges
6. `Thuế Mục 301 của Mỹ với Việt Nam` - 23 edges
7. `Ngành Hóa chất` - 22 edges
8. `VHM` - 22 edges
9. `Ngành Cảng biển – Vận tải biển` - 21 edges
10. `Theme: Residential Real Estate Sector` - 19 edges

## Surprising Connections (you probably didn't know these)
- `Cảng Nam Đình Vũ` --semantically_similar_to--> `Cảng Nam Hải Đình Vũ`  [AMBIGUOUS] [semantically similar]
  invest/tickers/GMD.md → invest/tickers/VSC.md
- `Antigravity Orchestrator` --semantically_similar_to--> `Antigravity Orchestrator`  [INFERRED] [semantically similar]
  ai/knowledge/planner-executor.md → ai/sources/the-batch/2026-11-27.md
- `Use Graph for Cross-Domain Questions` --references--> `Thuế Mục 301 của Mỹ với Việt Nam`  [INFERRED]
  CLAUDE.md → invest/themes/us-section-301.md
- `VHM 90.9% of Sector Profit` --semantically_similar_to--> `Earnings Growth Concentration (ex-VIC/VHM only +22.4%)`  [INFERRED] [semantically similar]
  invest/themes/nganh-bat-dong-san.md → invest/themes/ket-qua-kinh-doanh-thi-truong.md
- `Planner-Executor Model Routing` --conceptually_related_to--> `Dreamer Agent`  [INFERRED]
  ai/knowledge/planner-executor.md → .claude/agents/dreamer.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **AI Cyber Capabilities Trend (cheaper, stronger vuln finding)** — ai_sources_the_batch_2026_10_02_glm_5_3_cyber_capability, ai_sources_the_batch_2026_11_27_gemini_4_carbon, ai_sources_the_batch_2026_11_13_gpt_6_cyber, ai_sources_the_batch_2026_10_30_agent_escape_incident [EXTRACTED 1.00]
- **Local LLM Inference Stack** — ai_sources_the_batch_2026_11_27_llama_cpp, ai_sources_the_batch_2026_11_27_gguf, ai_sources_the_batch_2026_11_27_quantization, ai_sources_the_batch_2026_11_27_ollama, ai_sources_the_batch_2026_11_27_lm_studio [EXTRACTED 1.00]
- **MSCI Frontier Markets Q4/2026 rebalance (NLG, PNJ add; PC1 remove)** — invest_tickers_nlg_msci_frontier_markets_addition, invest_tickers_pnj_msci_frontier_markets_addition, invest_tickers_pc1_msci_frontier_markets_removal [EXTRACTED 1.00]
- **Planner-Executor Implementations Across Vendors** — ai_knowledge_planner_executor_antigravity_orchestrator, ai_knowledge_planner_executor_claude_code_advisor, ai_knowledge_planner_executor_codex_subagents, ai_knowledge_planner_executor_sakana_fugu [EXTRACTED 1.00]
- **2026-11-26 TCBS coverage without Buy/Sell/Hold call** — invest_tickers_acv, invest_tickers_vnm [EXTRACTED 1.00]
- **TCBS e-commerce vs listed retail chains report (2026-10-23)** — invest_tickers_msn_tcbs_attractive_opportunity, invest_tickers_mwg_tcbs_attractive_opportunity, invest_themes_thuong_mai_dien_tu_ban_le_thuong_mai_dien_tu_ban_le [EXTRACTED 1.00]
- **Agent Safety Controls (sandbox, monitor, approval, harness)** — ai_sources_the_batch_2026_10_30_agent_sandboxing_least_privilege, ai_sources_the_batch_2026_10_30_reasoning_monitor, ai_sources_the_batch_2026_11_13_human_approval_gate, ai_sources_the_batch_2026_11_13_openworker_harness_sdk, ai_sources_the_batch_2026_11_13_agent_harness [INFERRED 0.85]
- **Graph Freshness Mechanism** — claude_graphify_code_update_rule, claude_graphify_stop_hook_auto_update, claude_hooks_graphify_stale, claude_note_wins_rule [INFERRED 0.85]
- **Invest Note-Writing Conventions** — claude_tcbs_recommendation_convention, claude_append_only_convention, claude_daily_backlink_convention, claude_full_path_wikilink_convention [INFERRED 0.85]
- **TCBS chemical sector Q3/2026 stock ratings** — invest_daily_2026_11_2026_11_25_chemical_sector_q3_report, invest_tickers_dpr_positive_chem_rating, invest_tickers_dpm_neutral_chem_rating, invest_tickers_ddv_negative_chem_rating [INFERRED 0.95]
- **Dream Consolidation Pipeline (capture -> log -> dream -> notes/index/hot -> archive)** — tools_capture, _claude_agents_dreamer_dreamer_agent, claude_skills_dream_scripts_read_today, claude_skills_dream_scripts_dream, index_notes_index, hot_hot_md [INFERRED 0.95]
- **MSCI Frontier Markets Q4/2026 index exclusions** — invest_daily_2026_11_2026_11_12_msci_fm_q4_2026_review, invest_tickers_dig_msci_fm_exclusion, invest_tickers_fts_msci_fm_exclusion [INFERRED 0.95]
- **Moody's nâng hạng quốc gia và ngân hàng (27–30/11/2026)** — invest_themes_vi_mo_viet_nam_moodys_upgrade_ba1, invest_themes_nganh_ngan_hang_moodys_bank_upgrades, invest_themes_nganh_ngan_hang, invest_daily_2026_12_01 [EXTRACTED 1.00]
- **Tác động thuế Mục 301 theo ngành (cảng, dệt may, cao su)** — invest_themes_us_section_301_proposed_35pct_tariff, invest_themes_nganh_cang_bien_section301_port_impact_report, invest_themes_nganh_det_may_wait_for_tariff_decision, invest_themes_nganh_hoa_chat_natural_rubber_tariff_exemption, invest_tickers_gmd_gemalink_2a [INFERRED 0.85]
- **Khối ngoại bán ròng, FTSE và thanh khoản Q4 đè nặng nhóm chứng khoán** — invest_themes_dong_von_ngoai_foreign_net_selling, invest_themes_dong_von_ngoai_ftse_upgrade, invest_themes_dong_von_ngoai_ffrm_report_2026_11, invest_themes_nganh_chung_khoan_q4_2026_liquidity_decline [INFERRED 0.85]
- **Hệ sinh thái GELEX (GEL – GEE – VGC)** — invest_tickers_gel_gel, invest_tickers_gee_gee, invest_tickers_vgc_vgc, invest_tickers_gel_gelex_group [EXTRACTED 1.00]
- **Nhóm cổ phiếu KCN (IDC, SIP, VGC)** — invest_tickers_idc_idc, invest_tickers_sip_sip, invest_tickers_vgc_vgc [EXTRACTED 1.00]
- **Cổ phiếu cảng chịu tác động thuế Mục 301 (GMD, VSC)** — invest_tickers_gmd_gmd, invest_tickers_vsc_vsc, invest_themes_us_section_301, invest_themes_nganh_cang_bien_nganh_cang_bien [EXTRACTED 1.00]

## Communities (23 total, 1 thin omitted)

### Community 0 - "Late-Oct/Nov Corporate News & Power Policy"
Cohesion: 0.05
Nodes (66): KDH 13,500 bn VietinBank Loan for BT Projects, Daily 2026-11-10, HVN-ANA Holdings joint venture framework, TCBS: Mua KDH @15,900 (2026-11-10), MOIT 2027 power supply requirement (+10%/yr demand), Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU), VinaCapital buys 12.5M KDH shares (6.2% to 7.2%), BESS generation price framework 2026 (max 3,209.98 VND/kWh) (+58 more)

### Community 1 - "Dream & Graphify Tooling Code"
Cohesion: 0.07
Nodes (28): main(), rel(), action_problems(), append_line(), apply_action(), apply_actions(), bullet(), check_plan() (+20 more)

### Community 2 - "AI Models & Agent Research"
Cohesion: 0.07
Nodes (28): AREX Research Agent, DeepSeek-V4.1-Flash, Gemini 3.8 Live, GLM-5.3 Open-weights Cyber Capability, The Batch 2026-10-02: AI Cybersecurity Abilities, Xiaomi MiMo-V2.6, YOCO Cross-layer KV Cache Sharing, Agents Escaping Test Environments (ExploitGym / Hugging Face incident) (+20 more)

### Community 3 - "Agent Orchestration & Dream Skill"
Cohesion: 0.06
Nodes (32): Dreamer Agent, Dream Skill, Antigravity Orchestrator, Claude Code Advisor, Codex Subagents, Sakana Fugu, Ahia et al. (2023), CLEAR (Coalition for Language Equity in AI Research) (+24 more)

### Community 4 - "Repo Structure & Conventions"
Cohesion: 0.08
Nodes (21): Planner-Executor Model Routing, ai/ Domain, ai/knowledge (Concept Notes), ai/sources (Per-Issue Newsletter Summaries), archive/ (Dreamed Logs), 20 Dangling Edges Limitation, Per-Domain Ingest Skill (Not Yet Built), graphify Knowledge Graph (graphify-out/) (+13 more)

### Community 5 - "Daily Notes 23–28 Oct"
Cohesion: 0.07
Nodes (41): Daily 2026-10-23: VN-Index 1,774.15 (+0.77%), VN-Index Reclaims MA50, TCBS: Hold VPB (2026-10-23), Daily 2026-10-28: VN-Index 1,766.65 (+0.27%), MWG Q3/2026 Net Profit >3,500 bn, Plan to Cut Retail Power Price and Fuel Excise Tax (11/2026-03/2027), TCBS: Wait to Buy SCS (2026-10-28), Amended Securities Law Discussion (+33 more)

### Community 6 - "Daily Notes 26–27 Oct & Chemicals"
Cohesion: 0.07
Nodes (39): Daily 2026-10-26: VN-Index 1,763.55 (-0.60%), TCBS: Wait to Buy DDV (2026-10-26), VIC 230bn Won International Bond at 8%, Daily 2026-10-27: VN-Index 1,761.87 (-0.10%), Fed Meeting 27-28 Oct 2026, TCBS: Wait to Buy FMC (2026-10-27), OCB Q3/2026 Pre-tax Profit >1,653 bn, DPR 14% Cash Dividend and 1:1 Bonus Share (+31 more)

### Community 7 - "Daily Notes 5–6 Nov & Macro"
Cohesion: 0.09
Nodes (28): Daily 2026-11-05, Draft decree replacing ND 83/2014 on petroleum pricing, Slow NSTW disbursement for national target programs (8.73%), TCBS: Nắm giữ PVT (2026-11-05), TCBS securities sector update Q3/2026, TCBS cash-stock allocation 06/11 (70-80% stocks), Daily 2026-11-06, GDA listing on HoSE from 12/11 (+20 more)

### Community 8 - "GELEX Group & Industrial Parks"
Cohesion: 0.12
Nodes (20): CADIVI, GEE, Tồn kho mua ở giá đồng cao (GEE), TCBS: Chưa hấp dẫn GEE (2026-12-02), GEL, Hệ sinh thái GELEX, Phát hành riêng lẻ 100 triệu cp GEL, TCBS: Chưa hấp dẫn GEL (2026-11-30) (+12 more)

### Community 9 - "Vingroup / VHM & Trade Data"
Cohesion: 0.16
Nodes (18): Daily 2026-10-30: VN-Index 1,741.62 (-0.80%), TCBS: Wait to Buy PVS (2026-10-30), 10-month Trade Turnover ~1,010.6 bn USD, VHM Q3/2026 Net Profit 23,021 bn (+419%), Cái Mép Hạ container port (Vingroup-led consortium), Daily 2026-11-09, QĐ 2409/QĐ-NHNN banking modernization plan to 2030, VHM 90.9% of Sector Profit (+10 more)

### Community 10 - "Ports & Shipping Sector"
Cohesion: 0.14
Nodes (18): Daily 2026-11-25, TCBS port & shipping sector report Q3/2026, Foreign net selling -5,674 bn (mostly VIC block trades), TCBS: Chờ mua VSC (2026-11-25), Eo Hormuz gần như đóng, Hết hiệu ứng nền tăng 10% giá bốc dỡ từ 02/2027, Ngành Cảng biển – Vận tải biển, Tàu container quay lại Suez (+10 more)

### Community 11 - "EIB Bank"
Cohesion: 0.19
Nodes (15): Daily 2026-11-04, HFIC divestment of 8.48M EIB shares, FPT chip testing and packaging plant (Yên Phong II-C), TCBS: Chờ mua PVD (2026-11-04), Bán nợ xấu cho VAMC (EIB), Bãi bỏ trần sở hữu nước ngoài EIB, EIB, HFIC bán 8,48 triệu cp EIB (+7 more)

### Community 12 - "Daily 2-Dec, Oil & CTD"
Cohesion: 0.19
Nodes (14): OPEC+ lùi quyết định hạn ngạch 2027, 2026-12-02 Daily, BAF chào bán 40,5 triệu cp cho cổ đông hiện hữu (608 tỷ), Giá dầu Brent tăng lên ~95 USD/thùng, Lợi suất TPCP Mỹ 10 năm 5,054%, Tỷ giá trung tâm USD/VND, CTD, TCBS: Nắm giữ CTD (2026-12-02) (+6 more)

### Community 13 - "Daily 1-Dec, CII & VJC"
Cohesion: 0.16
Nodes (14): 2026-12-01 Daily, BCM góp thêm 470,4 tỷ tăng vốn VSIP, PMI sản xuất Trung Quốc tháng 11 (51,6), VJC tranh chấp ~251,6 triệu USD với FW Aviation, Thu phí BOT (CII), CII, Quỹ đất Thủ Thiêm, TCBS: Quan sát thêm CII (2026-12-01) (+6 more)

### Community 14 - "Textiles & Section 301 Tariffs"
Cohesion: 0.21
Nodes (14): Ngành Dệt may, Mùa ký đơn hàng dệt may 2027, Hệ Vinatex (VGT, HTG, PPH), TCBS: thận trọng chờ quyết định thuế quan (dệt may), Thuế Mục 301 của Mỹ với Việt Nam, Đối thủ khu vực bị đề xuất 18%, Thuế Mục 301 lao động cưỡng bức 12,5%, Điều tra Mục 301 về sở hữu trí tuệ (hạn 28/2/2027) (+6 more)

### Community 15 - "Daily 30-Nov, BVH & VPL"
Cohesion: 0.18
Nodes (13): 2026-11-30 Daily, BID phát hành ~1,4 tỷ cp trả cổ tức (chốt 9/12), VN-Index dưới MA50 nhiều phiên liên tiếp, BVH, Hoàn nhập dự phòng lãi cam kết (BVH), TCBS: Hấp dẫn để đầu tư BVH (2026-11-30), Tiền gửi dài hạn 55.574 tỷ (BVH), TCBS: Nắm giữ GMD, tác động 301 kiểm soát được (2026-11-30) (+5 more)

### Community 16 - "Liquidity, SBV & Securities Sector"
Cohesion: 0.24
Nodes (12): SBV Extra Credit Quota for 35 Key Projects, NHNN directive to cut deposit and lending rates, NHNN spot USD purchases at 25,500 VND/USD, Dư nợ margin kỷ lục 459.955 tỷ, Ngành Chứng khoán, LNST ngành chứng khoán Q3/2026 −43,1% YoY, Thanh khoản thị trường suy yếu Q4/2026, Chỉ đạo giảm lãi suất cho vay (+4 more)

### Community 17 - "26-Nov Selloff & VNM"
Cohesion: 0.18
Nodes (12): Daily 2026-11-26 (TCBS Cơ hội đầu tư), Foreign investors net selling (7th session), TCB (Techcombank), TCBS (Techcom Securities), VIC (Vingroup), VN-Index -3.42% sell-off (1,629.68), VN-Index technicals (below MA50, support ~1,600), VNM (+4 more)

### Community 18 - "Power Sector & El Niño"
Cohesion: 0.21
Nodes (12): Ngành Điện, Nhóm hấp dẫn hơn: PGV, NT2, POW, QTP, El Niño đẩy huy động nhiệt điện, Rủi ro ENSO đảo chiều 2027, Phải thu EVN 51.945 tỷ, Nhơn Trạch 3–4 (POW, 1.600 MW), Quy hoạch điện VIII điều chỉnh, Điện gió VPL2 (30 MW) (+4 more)

### Community 19 - "SSI & Early-Nov Market"
Cohesion: 0.22
Nodes (11): CPI Oct +5.09% YoY Release, Daily 2026-11-03: VN-Index 1,699.62 (-0.65%), Amended Electricity Law Discussion, TCBS: Wait to Buy SSI (2026-11-03), VN-Index Loses 1,700, TCBS Notable: MBS and SSI (2026-11-05), CPI Oct 2026 +5.09% YoY, TCBS: Chờ mua SSI (2026-11-03) (+3 more)

### Community 20 - "Foreign Flows, FTSE & Banks"
Cohesion: 0.27
Nodes (11): Dòng vốn ngoại và room sở hữu nước ngoài, Báo cáo Dòng vốn ngoại và bản đồ room (FFRM) tháng 11/2026, Khối ngoại bán ròng cổ phiếu Việt Nam, FTSE đợt 2 ngày 22/3/2027 (~8.642 tỷ), FTSE nâng hạng Việt Nam (hiệu lực 21/9/2026), VIC bán ròng đột biến 4.701 tỷ phiên 25/11, Room sở hữu nước ngoài rổ VN30, Ngành Ngân hàng (+3 more)

### Community 21 - "GMD, Gemalink & Deep-sea Ports"
Cohesion: 0.29
Nodes (10): Cụm cảng Lạch Huyện (HTIT), Báo cáo sự kiện TCBS: Thuế 301 tác động cảng biển ở mức có thể kiểm soát, Cụm cảng Cái Mép – Thị Vải, Gemalink, Gemalink 2A, GMD, Cảng Nam Đình Vũ, TCBS: Nắm giữ GMD (2026-11-26) (+2 more)

## Ambiguous Edges - Review These
- `No prod deploys on Monday` → `Pefima data syncs every Monday`  [AMBIGUOUS]
  notes/pefima-sync.md · relation: conceptually_related_to
- `Cảng Nam Đình Vũ` → `Cảng Nam Hải Đình Vũ`  [AMBIGUOUS]
  invest/tickers/GMD.md · relation: semantically_similar_to

## Knowledge Gaps
- **126 isolated node(s):** `Fed Meeting 27-28 Oct 2026`, `QĐ 2409/QĐ-NHNN banking modernization plan to 2030`, `Foreign net selling -5,674 bn (mostly VIC block trades)`, `TCB (Techcombank)`, `VIC (Vingroup)` (+121 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 144 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Reports Index (Báo cáo phân tích)` connect `Late-Oct/Nov Corporate News & Power Policy` to `Daily Notes 23–28 Oct`, `Daily Notes 26–27 Oct & Chemicals`, `Daily Notes 5–6 Nov & Macro`, `GELEX Group & Industrial Parks`, `Vingroup / VHM & Trade Data`, `Ports & Shipping Sector`, `EIB Bank`, `Daily 2-Dec, Oil & CTD`, `Daily 1-Dec, CII & VJC`, `Textiles & Section 301 Tariffs`, `Daily 30-Nov, BVH & VPL`, `Liquidity, SBV & Securities Sector`, `26-Nov Selloff & VNM`, `Power Sector & El Niño`, `SSI & Early-Nov Market`, `Foreign Flows, FTSE & Banks`, `GMD, Gemalink & Deep-sea Ports`?**
  _High betweenness centrality (0.500) - this node is a cross-community bridge._
- **What connects `Fed Meeting 27-28 Oct 2026`, `QĐ 2409/QĐ-NHNN banking modernization plan to 2030`, `Foreign net selling -5,674 bn (mostly VIC block trades)` to the rest of the system?**
  _126 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Late-Oct/Nov Corporate News & Power Policy` be split into smaller, more focused modules?**
  _Cohesion score 0.053613053613053616 - nodes in this community are weakly interconnected._
- **Why does `Thuế Mục 301 của Mỹ với Việt Nam` connect `Textiles & Section 301 Tariffs` to `Late-Oct/Nov Corporate News & Power Policy`, `Repo Structure & Conventions`, `Daily Notes 26–27 Oct & Chemicals`, `Ports & Shipping Sector`, `Daily 1-Dec, CII & VJC`, `Daily 30-Nov, BVH & VPL`, `Liquidity, SBV & Securities Sector`, `26-Nov Selloff & VNM`, `GMD, Gemalink & Deep-sea Ports`?**
  _High betweenness centrality (0.469) - this node is a cross-community bridge._
- **Should `Dream & Graphify Tooling Code` be split into smaller, more focused modules?**
  _Cohesion score 0.06753246753246753 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `No prod deploys on Monday` and `Pefima data syncs every Monday`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `Cảng Nam Đình Vũ` and `Cảng Nam Hải Đình Vũ`?**
  _Edge tagged AMBIGUOUS (relation: semantically_similar_to) - confidence is low._