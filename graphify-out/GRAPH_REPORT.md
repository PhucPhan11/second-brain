# Graph Report - second-brain  (2026-12-14)

## Corpus Check
- 32 files · ~76,955 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 853 nodes · 1557 edges · 45 communities (37 shown, 8 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 98 edges (avg confidence: 0.8)
- Token cost: 788,472 input · 0 output

## Community Hubs (Navigation)
- Graphify Hook and Tooling Scripts
- Daily Notes Oct 2026
- Daily Notes Early Dec 2026
- Dream Script Internals
- Daily Notes Late Oct-Nov 2026
- AI Newsletter Concepts
- Dreamer and Agent Routing
- Daily Notes Oct 27 Banks
- Daily Notes Nov 23 Real Estate
- Daily 2026-12-11
- Real Estate and Ports Q3 Results
- MBS Write Notes Script
- Daily Notes Nov 4 and Nov 25
- Daily 2026-12-01
- Daily 2026-12-10
- Ingest-MBS Skill
- Macro Theme Routing
- Macro and Banking Policy
- CII Infrastructure Group
- IDC Industrial Parks
- Repo Structure Conventions
- Daily Notes Nov 3
- TCBS Allocation Nov 6
- Daily 2026-11-30 Oil and Banks
- Daily 2026-12-07 Commodities
- Ingest-TCBS Note Formats
- Daily 2026-12-04 Securities
- Electricity Sector
- Foreign Flows and Blue Chips
- Cadivi and GEE
- Daily Nov 10 Power and Japan
- DXG Real Estate
- Daily Oct 30 PVS
- Industrial Park FDI
- Graph-Updater Agent
- Asset Allocation Scenarios
- Macro Growth and OMO
- MCP Config
- MBS CSV Rule
- MBS Privacy Rule
- MBS Ticker Rule
- PNJ MSCI Frontier
- Second Brain Root

## God Nodes (most connected - your core abstractions)
1. `Báo cáo phân tích` - 38 edges
2. `2026-12-07 (Thứ Hai)` - 26 edges
3. `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá)` - 26 edges
4. `2026-12-01 Daily` - 24 edges
5. `2026-12-04 (Thứ Sáu)` - 23 edges
6. `2026-12-02 Daily` - 22 edges
7. `2026-11-30 Daily` - 21 edges
8. `Ngành Hóa chất` - 20 edges
9. `VHM: Vinhomes` - 20 edges
10. `2026-12-10 (Thứ Năm)` - 20 edges

## Surprising Connections (you probably didn't know these)
- `VCB Private Placement 357.7m Shares at 49,815d (~17,817bn)` --semantically_similar_to--> `HHV Cuts Private Placement by 20m Shares`  [INFERRED] [semantically similar]
  invest/tickers/VCB.md → invest/tickers/HHV.md
- `Antigravity Orchestrator` --semantically_similar_to--> `Antigravity Orchestrator`  [INFERRED] [semantically similar]
  ai/knowledge/planner-executor.md → ai/sources/the-batch/2026-11-27.md
- `ingest-tcbs SKILL.md` --references--> `Báo cáo phân tích`  [EXTRACTED]
  .claude/skills/ingest-tcbs/SKILL.md → invest/reports/index.md
- `ingest-tcbs note-formats.md` --references--> `VJC: Vietjet`  [EXTRACTED]
  .claude/skills/ingest-tcbs/references/note-formats.md → invest/tickers/VJC.md
- `Token Tax (Tokenizer Language Bias)` --semantically_similar_to--> `Token Tax (The Batch section 3)`  [INFERRED] [semantically similar]
  ai/knowledge/token-tax.md → ai/sources/the-batch/2026-11-27.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **AI Cyber Capabilities Trend (cheaper, stronger vuln finding)** — ai_sources_the_batch_2026_10_02_glm_5_3_cyber_capability, ai_sources_the_batch_2026_11_27_gemini_4_carbon, ai_sources_the_batch_2026_11_13_gpt_6_cyber, ai_sources_the_batch_2026_10_30_agent_escape_incident [EXTRACTED 1.00]
- **Hệ sinh thái GELEX (GEL – GEE – VGC)** — invest_tickers_gel_gel, invest_tickers_gee_gee, invest_tickers_vgc_vgc, invest_tickers_gel_gelex_group [EXTRACTED 1.00]
- **Templates mapping to invest/ outputs** — claude_skills_ingest_tcbs_references_note_formats_daily_template, claude_skills_ingest_tcbs_references_note_formats_csv_row_format, claude_skills_ingest_tcbs_references_note_formats_ticker_entry_template, claude_skills_ingest_tcbs_references_note_formats_theme_entry_template, claude_skills_ingest_tcbs_references_note_formats_reports_index_row [EXTRACTED 1.00]
- **ingest-tcbs script pipeline (extract, fetch, check)** — claude_skills_ingest_tcbs_scripts_extract_eml, claude_skills_ingest_tcbs_scripts_fetch_pdfs, claude_skills_ingest_tcbs_scripts_check, claude_skills_ingest_tcbs_skill [EXTRACTED 1.00]
- **Local LLM Inference Stack** — ai_sources_the_batch_2026_11_27_llama_cpp, ai_sources_the_batch_2026_11_27_gguf, ai_sources_the_batch_2026_11_27_quantization, ai_sources_the_batch_2026_11_27_ollama, ai_sources_the_batch_2026_11_27_lm_studio [EXTRACTED 1.00]
- **MBS Morning Brief 2026-12-10 Ticker News** — invest_tickers_cii_cii_stake_in_pc1, invest_tickers_eib_viconship_exit, invest_tickers_hhv_private_placement_cut, invest_tickers_ntp_cash_dividend_2026, invest_tickers_pvd_new_rig, invest_tickers_vcb_mb_stake_purchase, invest_tickers_vea_honda_dividend_receivable [EXTRACTED 1.00]
- **Planner-Executor Implementations Across Vendors** — ai_knowledge_planner_executor_antigravity_orchestrator, ai_knowledge_planner_executor_claude_code_advisor, ai_knowledge_planner_executor_codex_subagents, ai_knowledge_planner_executor_sakana_fugu [EXTRACTED 1.00]
- **2026-11-26 TCBS coverage without Buy/Sell/Hold call** — invest_tickers_acv, invest_tickers_vnm [EXTRACTED 1.00]
- **TCBS Chờ mua recommendations, 3–9/12/2026** — invest_tickers_plc_tcbs_cho_mua_2026_12_03, invest_tickers_fmc_tcbs_cho_mua_2026_12_04, invest_tickers_bmp_tcbs_cho_mua_2026_12_08 [EXTRACTED 1.00]
- **TCBS báo cáo giá hàng hoá tháng 11/2026: nhận định DN niêm yết (2026-12-07)** — invest_tickers_bsr_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpm_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpr_tcbs_dang_theo_doi_2026_12_07, invest_tickers_hvn_tcbs_hap_dan_2026_12_07, invest_tickers_vjc_tcbs_trung_lap_2026_12_07 [EXTRACTED 1.00]
- **TCBS Luật Điện lực sửa đổi 2026: xếp hạng tác động (2026-12-04)** — invest_tickers_geg_tcbs_luat_dien_luc_2026_12_04, invest_tickers_pvs_tcbs_luat_dien_luc_2026_12_04 [EXTRACTED 1.00]
- **TCBS e-commerce vs listed retail chains report (2026-10-23)** — invest_tickers_msn_tcbs_attractive_opportunity, invest_tickers_mwg_tcbs_attractive_opportunity, invest_themes_thuong_mai_dien_tu_ban_le_thuong_mai_dien_tu_ban_le [EXTRACTED 1.00]
- **TCBS Wait-to-Buy Recommendations** — invest_tickers_ntp_tcbs_wait_to_buy, invest_tickers_pvd_tcbs_wait_to_buy, invest_tickers_vsc_tcbs_wait_to_buy [EXTRACTED 1.00]
- **Agent Safety Controls (sandbox, monitor, approval, harness)** — ai_sources_the_batch_2026_10_30_agent_sandboxing_least_privilege, ai_sources_the_batch_2026_10_30_reasoning_monitor, ai_sources_the_batch_2026_11_13_human_approval_gate, ai_sources_the_batch_2026_11_13_openworker_harness_sdk, ai_sources_the_batch_2026_11_13_agent_harness [INFERRED 0.85]
- **BOT Infrastructure Stocks: Toll Income vs Leverage and Dilution** — invest_tickers_cii_bot_toll_rights, invest_tickers_cii_high_leverage_risk, invest_tickers_cii_convertible_bond_dilution, invest_tickers_hhv_bot_toll_revenue, invest_tickers_hhv_dilution_risk [INFERRED 0.85]
- **TCBS chemical sector Q3/2026 stock ratings** — invest_daily_2026_11_2026_11_25_chemical_sector_q3_report, invest_tickers_ddv_negative_chem_rating [INFERRED 0.95]
- **Dream Consolidation Pipeline (capture -> log -> dream -> notes/index/hot -> archive)** — tools_capture, _claude_agents_dreamer_dreamer_agent, claude_skills_dream_scripts_read_today, claude_skills_dream_scripts_dream, index_notes_index, hot_hot_md [INFERRED 0.95]
- **MSCI Frontier Markets Q4/2026 index exclusions** — invest_daily_2026_11_2026_11_12_msci_fm_q4_2026_review, invest_tickers_fts_msci_fm_exclusion [INFERRED 0.95]
- **Chuỗi khuyến nghị phân bổ 70–80% cổ phiếu của TCBS** — invest_themes_phan_bo_tai_san_tcbs_tcbs_phan_bo_70_80_2026_11_06, invest_themes_phan_bo_tai_san_tcbs_tcbs_phan_bo_70_80_2026_12_04, invest_themes_phan_bo_tai_san_tcbs_tcbs_phan_bo_70_80_2026_12_11 [EXTRACTED 1.00]
- **Ba luật BĐS 2026: tác động lên DIG, DXG, KDH, NLG, VGC, VHM** — invest_tickers_dig_tcbs_three_laws_impact_2026_12_09, invest_tickers_dxg_tcbs_three_laws_impact_2026_12_09, invest_tickers_kdh_tcbs_three_laws_impact_2026_12_09, invest_tickers_nlg_tcbs_three_laws_impact_2026_12_09, invest_tickers_vgc_tcbs_three_laws_impact_2026_12_09, invest_tickers_vhm_tcbs_three_laws_impact_2026_12_09 [EXTRACTED 1.00]

## Communities (45 total, 8 thin omitted)

### Community 0 - "Graphify Hook and Tooling Scripts"
Cohesion: 0.06
Nodes (46): main(), rel(), after_colon(), build(), canon(), checks(), pct_check(), close() (+38 more)

### Community 1 - "Daily Notes Oct 2026"
Cohesion: 0.06
Nodes (52): Daily 2026-10-23: VN-Index 1,774.15 (+0.77%), KDH 13,500 bn VietinBank Loan for BT Projects, VN-Index Reclaims MA50, TCBS: Hold VPB (2026-10-23), Daily 2026-10-28: VN-Index 1,766.65 (+0.27%), MWG Q3/2026 Net Profit >3,500 bn, Plan to Cut Retail Power Price and Fuel Excise Tax (11/2026-03/2027), TCBS: Wait to Buy SCS (2026-10-28) (+44 more)

### Community 2 - "Daily Notes Early Dec 2026"
Cohesion: 0.06
Nodes (51): 2026-12-03 (Thứ Năm), TCB hoàn tất vay hợp vốn quốc tế 1,45 tỷ USD, TCBS: Tiếp tục nắm giữ HHV, vùng ~8.800 đ hợp lý tích luỹ (2026-12-03), Tàu chở dầu cháy ngoài khơi Fujairah và eo Hormuz (4–5/12), 2026-12-08 (Thứ Ba), Giá PVC giao ngay Trung Quốc (5.025 CNY/tấn, −16% từ đỉnh), MSR tạm ứng cổ tức tiền 27,5% (chốt 18/12), Đánh giá nhanh cuộc họp Fed ngày 09/12 (+43 more)

### Community 3 - "Dream Script Internals"
Cohesion: 0.08
Nodes (26): action_problems(), append_line(), apply_action(), apply_actions(), bullet(), check_plan(), commit(), Doc (+18 more)

### Community 4 - "Daily Notes Late Oct-Nov 2026"
Cohesion: 0.06
Nodes (47): Daily 2026-10-26: VN-Index 1,763.55 (-0.60%), TCBS: Wait to Buy DDV (2026-10-26), SBV Extra Credit Quota for 35 Key Projects, VIC 230bn Won International Bond at 8%, Daily 2026-11-05, DPM raises 2026 profit plan to 1,445 bn, Draft decree replacing ND 83/2014 on petroleum pricing, Slow NSTW disbursement for national target programs (8.73%) (+39 more)

### Community 5 - "AI Newsletter Concepts"
Cohesion: 0.07
Nodes (28): AREX Research Agent, DeepSeek-V4.1-Flash, Gemini 3.8 Live, GLM-5.3 Open-weights Cyber Capability, The Batch 2026-10-02: AI Cybersecurity Abilities, Xiaomi MiMo-V2.6, YOCO Cross-layer KV Cache Sharing, Agents Escaping Test Environments (ExploitGym / Hugging Face incident) (+20 more)

### Community 6 - "Dreamer and Agent Routing"
Cohesion: 0.06
Nodes (32): Dreamer Agent, Dream Skill, Antigravity Orchestrator, Claude Code Advisor, Codex Subagents, Sakana Fugu, Ahia et al. (2023), CLEAR (Coalition for Language Equity in AI Research) (+24 more)

### Community 7 - "Daily Notes Oct 27 Banks"
Cohesion: 0.08
Nodes (41): Daily 2026-10-27: VN-Index 1,761.87 (-0.10%), Fed Meeting 27-28 Oct 2026, TCBS: Wait to Buy FMC (2026-10-27), OCB Q3/2026 Pre-tax Profit >1,653 bn, VCB chào bán riêng lẻ 357,7 triệu cp (Mizuho lên 16,5%), 2026-12-09 (Thứ Tư), CMG cổ tức 2025 bằng cổ phiếu tỷ lệ 100:10, MBB kết thúc chào bán riêng lẻ 199,88 triệu cp (+33 more)

### Community 8 - "Daily Notes Nov 23 Real Estate"
Cohesion: 0.07
Nodes (39): US AI stock selloff (Nasdaq -5.52%, 5/11), TCBS residential real estate update Q3/2026, Daily 2026-11-23, TCBS: Chờ mua DHA (2026-11-23), PNJ unable to fully honor T+120 cash buyback policy, Amended Real Estate Business Law (effective 1/7/2027), Record USD/VND central rate (25,668), TCBS report: SHB Q3/2026 results (+31 more)

### Community 9 - "Daily 2026-12-11"
Cohesion: 0.07
Nodes (37): 2026-12-11 (Thứ Sáu), BIDV chào bán 8.000 tỷ trái phiếu đợt 1, Brent giảm sau nghị quyết chiến sự Iran tại Hạ viện Mỹ, DGC nâng công suất dự án Hoá chất Đức Giang Nghi Sơn, HDB thành lập HDBank Global (vốn 3.000 tỷ), Khối ngoại bán ròng 734,7 tỷ, phiên thứ hai liên tiếp, Quốc tế: vàng −4,42%, DXY −1,00%, Nasdaq −3,03%, MBS (sáng 11/12): phiên 10/12 VN-Index 1.672,03 (+29 more)

### Community 10 - "Real Estate and Ports Q3 Results"
Cohesion: 0.09
Nodes (35): VHM Q3/2026 Net Profit 23,021 bn (+419%), BSR raises 2026 profit plan to ~18,600 bn, Cái Mép Hạ container port (Vingroup-led consortium), Daily 2026-11-09, QĐ 2409/QĐ-NHNN banking modernization plan to 2030, Eo Hormuz gần như đóng, Cụm cảng Lạch Huyện (HTIT), Hết hiệu ứng nền tăng 10% giá bốc dỡ từ 02/2027 (+27 more)

### Community 11 - "MBS Write Notes Script"
Cohesion: 0.17
Nodes (14): already(), append(), Brief, one(), daily_rel(), dm(), dmy(), link() (+6 more)

### Community 12 - "Daily Notes Nov 4 and Nov 25"
Cohesion: 0.10
Nodes (28): Daily 2026-11-04, HFIC divestment of 8.48M EIB shares, FPT chip testing and packaging plant (Yên Phong II-C), TCBS: Chờ mua PVD (2026-11-04), TCBS: Chờ mua VSC (2026-11-25), EIB (Eximbank), EIB Foreign Ownership Cap Removed (AGM 14/10), HFIC Sells 8.48m EIB Shares (+20 more)

### Community 13 - "Daily 2026-12-01"
Cohesion: 0.14
Nodes (20): 2026-12-01 Daily, BCM góp thêm 470,4 tỷ tăng vốn VSIP, PMI sản xuất Trung Quốc tháng 11 (51,6), VJC tranh chấp ~251,6 triệu USD với FW Aviation, Đấu thầu tập trung thuốc 2026–2028, DBD, Nhà máy Nhơn Hội (EU-GMP), TCBS: Chưa hấp dẫn DBD (2026-12-01) (+12 more)

### Community 14 - "Daily 2026-12-10"
Cohesion: 0.13
Nodes (18): 2026-12-10 (Thứ Năm), ADB nâng dự báo ASEAN, Việt Nam dẫn đầu 9%; World Bank: tăng trưởng cao nhất 3 thập kỷ, Nhóm CII tăng sở hữu PC1 lên 15,39%, FOMC tăng lãi suất 0,25 điểm % lên 4–4,25% (12/2026), HHV giảm 20 triệu cp trong phương án chào bán riêng lẻ, Thủ tướng: hoàn tất đàm phán thương mại với Mỹ, chuẩn bị công bố kết quả, Khối ngoại mua ròng phiên 9/12: MBS 407,0 tỷ vs TCBS 405,4 tỷ, Moody's nâng hạng tín nhiệm BIDV lên mức cao nhất Việt Nam (+10 more)

### Community 15 - "Ingest-MBS Skill"
Cohesion: 0.14
Nodes (16): ingest-mbs SKILL.md, Append ## MBS (sáng DD/MM) Section to Existing Daily, Per-date Brief JSON ($OUT/<date>.json), Diacritic/OCR Typo Fixes in Review, Do Not Open Images Unless REVIEW, Idempotent Note Writing (skip existing MBS entry), inbox/mbs/, inbox/_processed/mbs/ (+8 more)

### Community 16 - "Macro Theme Routing"
Cohesion: 0.17
Nodes (14): VN-Index dưới MA50 nhiều phiên liên tiếp, 2026-12-02 Daily, BAF chào bán 40,5 triệu cp cho cổ đông hiện hữu (608 tỷ), Lợi suất TPCP Mỹ 10 năm 5,054%, Dòng vốn ngoại và room sở hữu nước ngoài, Khối ngoại bán ròng 1.990 tỷ ngày 8/12, chủ yếu MCH qua thoả thuận, Báo cáo FFRM Dòng vốn ngoại và bản đồ room tháng 11/2026 (TCBS), FTSE nâng hạng đợt 2 (22/3/2027, ~8.642 tỷ) (+6 more)

### Community 17 - "Macro and Banking Policy"
Cohesion: 0.16
Nodes (15): CPI Oct +5.09% YoY Release, NHNN directive to cut deposit and lending rates, NHNN spot USD purchases at 25,500 VND/USD, Kịch bản VN-Index 1–3 tuần 11/12 (tăng 30% 1.680–1.710 / ngang 45% / giảm 25%), Nhóm nên nắm giữ: Ngân hàng, Xây dựng & vật liệu, Bán lẻ, Nhóm nên tránh 11/12: Lọc dầu (BSR, PLX), Phân bón (DPM, DCM), TCBS: Duy trì vị thế 70–80% cổ phiếu (2026-12-11, tuần thứ 8 liên tiếp), Báo cáo TCBS Vĩ mô 10 tháng 2026 – tác động thị trường vốn (+7 more)

### Community 18 - "CII Infrastructure Group"
Cohesion: 0.16
Nodes (14): CII BOT Toll Collection Rights (~15,000bn), CII (Ho Chi Minh City Infrastructure Investment), CII Group Raises PC1 Stake to 15.39%, CII Convertible Bond Dilution (5,218bn, conversion 11,500d), CII High Leverage Risk (debt 28,770bn, interest = 88% gross profit), TCBS CII Q3/2026 Earnings Update (observe deleveraging), Thu Thiem Land Bank, HHV BOT Toll Revenue (Cu Mong, Bac Giang-Lang Son) (+6 more)

### Community 19 - "IDC Industrial Parks"
Cohesion: 0.17
Nodes (13): Nhà thầu số 1 chu kỳ hạ tầng – FDI, TCBS: sự kiện FDI 11T2026, IDC tác động Tích cực (2026-12-10), IDC, Cho thuê đất KCN (IDC), IDC KQKD Q3/2026: LNST mẹ 493 tỷ (−41,5%), TCBS: Nắm giữ IDC (2026-11-30), TCBS: sự kiện FDI 11T2026, VGC tác động Tích cực (2026-12-10), Động lực VGC: cho thuê KCN và kính có lãi trở lại (+5 more)

### Community 20 - "Repo Structure Conventions"
Cohesion: 0.20
Nodes (12): ai/ domain, Append-only tickers/themes convention, Domain-based repo structure, dream skill, graphify rules and auto-update, ingest-tcbs and ingest-mbs skills, invest/ domain, market-daily.csv data format (+4 more)

### Community 21 - "Daily Notes Nov 3"
Cohesion: 0.24
Nodes (12): Daily 2026-11-03: VN-Index 1,699.62 (-0.65%), DPR 14% Cash Dividend and 1:1 Bonus Share, Amended Electricity Law Discussion, TCBS: Wait to Buy SSI (2026-11-03), VN-Index Loses 1,700, DPR cổ tức tiền 14% và cổ phiếu thưởng 1:1, DPR: Cao su Đồng Phú, TCBS: DPR đáng theo dõi, nhóm cao su trung lập (2026-12-07) (+4 more)

### Community 22 - "TCBS Allocation Nov 6"
Cohesion: 0.21
Nodes (12): TCBS cash-stock allocation 06/11 (70-80% stocks), Daily 2026-11-06, GDA listing on HoSE from 12/11, TCBS Vietnam macro 10M/2026 report, TCBS: Nắm giữ VHM (2026-11-06), Khuyến nghị phân bổ Tiền mặt – Cổ phiếu (TCBS, hằng tuần), TCBS: Duy trì vị thế 70–80% cổ phiếu (2026-11-06), Lọc dầu, xăng dầu (BSR, PLX) nhóm nên tránh (phân bổ TCBS 04/12) (+4 more)

### Community 23 - "Daily 2026-11-30 Oil and Banks"
Cohesion: 0.20
Nodes (12): 2026-11-30 Daily, BID phát hành ~1,4 tỷ cp trả cổ tức (chốt 9/12), OPEC+ lùi quyết định hạn ngạch 2027, Giá dầu Brent tăng lên ~95 USD/thùng, BVH, Hoàn nhập dự phòng lãi cam kết (BVH), TCBS: Hấp dẫn để đầu tư BVH (2026-11-30), Tiền gửi dài hạn 55.574 tỷ (BVH) (+4 more)

### Community 24 - "Daily 2026-12-07 Commodities"
Cohesion: 0.33
Nodes (11): 2026-12-07 (Thứ Hai), Synergy Investing Asia (Kokuyo) chào mua công khai 18,19% TLG, Giá hàng hoá và cổ phiếu liên quan, Báo cáo TCBS Cập nhật Giá hàng hoá tháng 11/2026: dầu, thép, cao su, phân đạm, Giá dầu Brent bình quân tháng 11/2026 95,3 USD/thùng, TCBS: HPG, HVN hấp dẫn; BSR, DPM kém khả quan; cao su trung lập (2026-12-07), TCBS: BSR kém khả quan (2026-12-07), TCBS: DPM kém khả quan (2026-12-07) (+3 more)

### Community 25 - "Ingest-TCBS Note Formats"
Cohesion: 0.20
Nodes (8): ingest-tcbs note-formats.md, market-daily.csv row format, Daily note template, New ticker file header template, TCBS 1-click header line format, reports/index row format, Theme entry template, Ticker entry template

### Community 26 - "Daily 2026-12-04 Securities"
Cohesion: 0.31
Nodes (11): 2026-12-04 (Thứ Sáu), HCM thành Thành viên bù trừ chung VSDC (mô hình CCP), Báo cáo TCBS Cập nhật ngành Chứng khoán Q3/2026, Dư nợ margin kỷ lục (459.955 tỷ Q3/2026), Dự thảo sửa đổi Thông tư 121 (cho vay ký quỹ ≤200% VCSH; trái phiếu một tổ chức ≤15%), Ngành Chứng khoán (công ty chứng khoán), TCBS: MBS và SSI đáng chú ý (2026-11-05), TCBS: Dự thảo TT121 "Trung tính" với ngành chứng khoán (2026-12-04) (+3 more)

### Community 27 - "Electricity Sector"
Cohesion: 0.29
Nodes (11): Ngành Điện, Báo cáo TCBS Cập nhật Ngành Điện Q3/2026, El Niño 2026 (động lực lợi nhuận nhiệt điện), Cơ chế giá công suất (kèm Qc), Luật Điện lực (sửa đổi) 2026 (giá công suất, khoá giá trúng thầu; hiệu lực 01/06/2027), Nhiệt điện Thái Bình 2 (hợp đồng mua bán điện EVN – Petrovietnam), Quy hoạch điện VIII điều chỉnh, TCBS: "Không mua đuổi theo tin" Luật Điện lực; ưu tiên POW, REE, GEG, HDG (2026-12-04) (+3 more)

### Community 28 - "Foreign Flows and Blue Chips"
Cohesion: 0.22
Nodes (10): Foreign investors net selling (7th session), TCB (Techcombank), VIC (Vingroup), VNM, Cổ tức đợt 2/2026 VNM 15%, Giá sữa nguyên liệu, Quỹ Kenno Vietnam Fund mua thêm VNM (2026-12-11), Lãi liên doanh, liên kết (VNM) (+2 more)

### Community 29 - "Cadivi and GEE"
Cohesion: 0.25
Nodes (9): CADIVI, GEE, Tồn kho mua ở giá đồng cao (GEE), TCBS: Chưa hấp dẫn GEE (2026-12-02), GEL, Hệ sinh thái GELEX, Phát hành riêng lẻ 100 triệu cp GEL, TCBS: Chưa hấp dẫn GEL (2026-11-30) (+1 more)

### Community 30 - "Daily Nov 10 Power and Japan"
Cohesion: 0.38
Nodes (7): Daily 2026-11-10, HVN-ANA Holdings joint venture framework, MOIT 2027 power supply requirement (+10%/yr demand), Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU), BESS generation price framework 2026 (max 3,209.98 VND/kWh), HVN liên doanh với ANA Holdings đường bay Việt–Nhật, HVN: Vietnam Airlines

### Community 31 - "DXG Real Estate"
Cohesion: 0.29
Nodes (7): DXG vay nợ Q3/2026: dư nợ 5.576 tỷ, vay/VCSH 0,26, đánh giá Vững, DXG: Bluemarq Group (Đất Xanh), DXG KQKD Q3/2026: LNST mẹ 15 tỷ (−83,6%), quý yếu nhất 11 quý, Rủi ro DXG: dòng tiền 9 tháng âm ~1.837 tỷ, phải thu 14.589 tỷ, TCBS: DXG không khuyến nghị, P/B ~0,9 (2026-11-30), TCBS: DXG hưởng lợi TRUNG BÌNH từ ba luật BĐS 2026 (2026-12-09), Dự án The Privé (bàn giao 2027)

### Community 32 - "Daily Oct 30 PVS"
Cohesion: 0.47
Nodes (6): Daily 2026-10-30: VN-Index 1,741.62 (-0.80%), TCBS: Wait to Buy PVS (2026-10-30), 10-month Trade Turnover ~1,010.6 bn USD, PVS: PTSC, TCBS: Chờ mua PVS (2026-10-30), TCBS: PVS tác động TRUNG BÌNH, gián tiếp từ Luật Điện lực sửa đổi (2026-12-04)

### Community 33 - "Industrial Park FDI"
Cohesion: 0.60
Nodes (6): Ngành bất động sản khu công nghiệp, Báo cáo sự kiện FDI 11 tháng 2026 và cổ phiếu KCN (TCBS), Becamex BCM chia cổ tức bằng cổ phiếu 14%, Đánh giá tác động cổ phiếu KCN: KBC, VGC, IDC, BCM tích cực; SZC trung tính, FDI thực hiện 11T/2026 26,80 tỷ USD (+13,6%), Rủi ro thuế Mục 301 với quyết định đầu tư 2027

### Community 34 - "Graph-Updater Agent"
Cohesion: 0.50
Nodes (4): graph-updater agent, graphify skill (. --update), graphify_stale Stop hook, Sonnet extraction subagents

### Community 35 - "Asset Allocation Scenarios"
Cohesion: 0.50
Nodes (4): Kịch bản VN-Index 1–3 tuần 04/12 (tăng 30% / đi ngang 45% / giảm 25%), Nhóm nên tránh: Dệt may (TNG, TCM), Lọc dầu – xăng dầu (BSR, PLX), TCBS: Duy trì vị thế 70–80% cổ phiếu / 20–30% tiền mặt (2026-12-04), Moody's nâng hạng tín nhiệm Việt Nam Ba2 → Ba1 (27/11/2026)

### Community 36 - "Macro Growth and OMO"
Cohesion: 0.67
Nodes (3): ADB, World Bank nâng dự báo tăng trưởng Việt Nam (9%, 9,2%), Nghị quyết 418/NQ-CP (GDP ≥10%, lạm phát ~4,5%), NHNN hút ròng 11.218,4 tỷ qua OMO (tuần 30/11–4/12)

## Ambiguous Edges - Review These
- `No prod deploys on Monday` → `Pefima data syncs every Monday`  [AMBIGUOUS]
  notes/pefima-sync.md · relation: conceptually_related_to

## Knowledge Gaps
- **220 isolated node(s):** `inbox/_processed/tcbs`, `VN-Index Reclaims MA50`, `Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU)`, `CMG cổ tức 2025 bằng cổ phiếu tỷ lệ 100:10`, `Earnings Growth Concentration (ex-VIC/VHM only +22.4%)` (+215 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 264 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Báo cáo phân tích` connect `Daily Notes Early Dec 2026` to `Graphify Hook and Tooling Scripts`, `Daily Notes Oct 2026`, `Daily Oct 30 PVS`, `Daily Notes Late Oct-Nov 2026`, `Daily Notes Oct 27 Banks`, `Daily Notes Nov 23 Real Estate`, `Real Estate and Ports Q3 Results`, `Daily Notes Nov 4 and Nov 25`, `Daily 2026-12-01`, `Macro Theme Routing`, `Daily Notes Nov 3`, `TCBS Allocation Nov 6`, `Daily 2026-11-30 Oil and Banks`, `Daily 2026-12-07 Commodities`, `Ingest-TCBS Note Formats`, `Daily 2026-12-04 Securities`, `Foreign Flows and Blue Chips`, `Daily Nov 10 Power and Japan`?**
  _High betweenness centrality (0.526) - this node is a cross-community bridge._
- **What connects `inbox/_processed/tcbs`, `VN-Index Reclaims MA50`, `Vietnam-Japan agreements (Ô Môn 3 JICA loan, nuclear MoU)` to the rest of the system?**
  _220 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Graphify Hook and Tooling Scripts` be split into smaller, more focused modules?**
  _Cohesion score 0.05671466353217749 - nodes in this community are weakly interconnected._
- **Why does `ingest-tcbs SKILL.md` connect `Graphify Hook and Tooling Scripts` to `Ingest-TCBS Note Formats`, `Daily Notes Early Dec 2026`?**
  _High betweenness centrality (0.384) - this node is a cross-community bridge._
- **Should `Daily Notes Oct 2026` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `Planner-Executor Model Routing` connect `Dreamer and Agent Routing` to `AI Newsletter Concepts`?**
  _High betweenness centrality (0.122) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `No prod deploys on Monday` and `Pefima data syncs every Monday`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._