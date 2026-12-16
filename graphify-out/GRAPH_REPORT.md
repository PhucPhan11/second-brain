# Graph Report - second-brain  (2026-12-16)

## Corpus Check
- 40 files · ~88,439 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 941 nodes · 1635 edges · 58 communities (50 shown, 8 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 96 edges (avg confidence: 0.82)
- Token cost: 452,094 input · 0 output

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
- CRLF Restamp Rule
- No Overwrite Rule
- PNJ MSCI Frontier
- Second Brain Root
- Community 45
- Community 46
- Community 47
- Community 48
- Community 49
- Community 50
- Community 51
- Community 52
- Community 53
- Community 56
- Community 57

## God Nodes (most connected - your core abstractions)
1. `Báo cáo phân tích` - 36 edges
2. `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá)` - 34 edges
3. `Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất)` - 27 edges
4. `2026-12-01 Daily` - 24 edges
5. `2026-12-07 (Thứ Hai)` - 24 edges
6. `TCBS Outlook 2027 - Báo cáo Chiến lược đầu tư 'Vững danh mục, bền tăng trưởng'` - 23 edges
7. `2026-11-30 Daily` - 21 edges
8. `2026-12-04 (Thứ Sáu)` - 21 edges
9. `2026-12-10 (Thứ Năm)` - 20 edges
10. `2026-12-02 Daily` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Planner-Executor Model Routing` --conceptually_related_to--> `Dreamer Agent`  [INFERRED]
  ai/knowledge/planner-executor.md → .claude/agents/dreamer.md
- `ingest-tcbs SKILL.md` --references--> `Báo cáo phân tích`  [EXTRACTED]
  .claude/skills/ingest-tcbs/SKILL.md → invest/reports/index.md
- `ingest-tcbs note-formats.md` --references--> `VJC: Vietjet`  [EXTRACTED]
  .claude/skills/ingest-tcbs/references/note-formats.md → invest/tickers/VJC.md
- `Theme routing (macro, foreign flow, Section 301)` --references--> `Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất)`  [EXTRACTED]
  .claude/skills/ingest-tcbs/SKILL.md → invest/themes/us-section-301.md
- `Theme routing (macro, foreign flow, Section 301)` --references--> `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá)`  [EXTRACTED]
  .claude/skills/ingest-tcbs/SKILL.md → invest/themes/vi-mo-viet-nam.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **AI Cyber Capabilities Trend (cheaper, stronger vuln finding)** — ai_sources_the_batch_2026_10_02_glm_5_3_cyber_capability, ai_sources_the_batch_2026_11_27_gemini_4_carbon, ai_sources_the_batch_2026_11_13_gpt_6_cyber, ai_sources_the_batch_2026_10_30_agent_escape_incident [EXTRACTED 1.00]
- **Hệ sinh thái GELEX (GEL – GEE – VGC)** — invest_tickers_gel_gel, invest_tickers_gee_gee, invest_tickers_vgc_vgc, invest_tickers_gel_gelex_group [EXTRACTED 1.00]
- **Templates mapping to invest/ outputs** — claude_skills_ingest_tcbs_references_note_formats_daily_template, claude_skills_ingest_tcbs_references_note_formats_csv_row_format, claude_skills_ingest_tcbs_references_note_formats_ticker_entry_template, claude_skills_ingest_tcbs_references_note_formats_theme_entry_template, claude_skills_ingest_tcbs_references_note_formats_reports_index_row [EXTRACTED 1.00]
- **ingest-tcbs script pipeline (extract, fetch, check)** — claude_skills_ingest_tcbs_scripts_extract_eml, claude_skills_ingest_tcbs_scripts_fetch_pdfs, claude_skills_ingest_tcbs_scripts_check, claude_skills_ingest_tcbs_skill [EXTRACTED 1.00]
- **Local LLM Inference Stack** — ai_sources_the_batch_2026_11_27_llama_cpp, ai_sources_the_batch_2026_11_27_gguf, ai_sources_the_batch_2026_11_27_quantization, ai_sources_the_batch_2026_11_27_ollama, ai_sources_the_batch_2026_11_27_lm_studio [EXTRACTED 1.00]
- **MBS Morning Brief 2026-12-10 Ticker News** — invest_tickers_cii_cii_stake_in_pc1, invest_tickers_eib_viconship_exit, invest_tickers_hhv_private_placement_cut, invest_tickers_ntp_cash_dividend_2026, invest_tickers_pvd_new_rig, invest_tickers_vcb_mb_stake_purchase, invest_tickers_vea_honda_dividend_receivable [EXTRACTED 1.00]
- **Outlook 2027 scenario framework (scenarios, P/E method, signal dashboard, portfolios)** — invest_outlook_2027_three_scenarios, invest_outlook_2027_pe_from_interest_rate_method, invest_outlook_2027_signal_dashboard, invest_outlook_2027_three_model_portfolios [EXTRACTED 1.00]
- **Outlook 2027 sector view entries appended to theme files** — invest_themes_nganh_khu_cong_nghiep_outlook_2027_positive_view, invest_themes_nganh_dien_outlook_2027_positive_view, invest_themes_nganh_chung_khoan_outlook_2027_neutral_plus_view, invest_themes_nganh_bat_dong_san_outlook_2027_neutral_view, invest_themes_nganh_dau_khi_outlook_2027_cautious_view, invest_themes_nganh_det_may_outlook_2027_export_cautious_view [EXTRACTED 1.00]
- **Planner-Executor Implementations Across Vendors** — ai_knowledge_planner_executor_antigravity_orchestrator, ai_knowledge_planner_executor_claude_code_advisor, ai_knowledge_planner_executor_codex_subagents, ai_knowledge_planner_executor_sakana_fugu [EXTRACTED 1.00]
- **2026-11-26 TCBS coverage without Buy/Sell/Hold call** — invest_tickers_acv, invest_tickers_vnm [EXTRACTED 1.00]
- **TCBS Chờ mua recommendations, 3–9/12/2026** — invest_tickers_plc_tcbs_cho_mua_2026_12_03, invest_tickers_fmc_tcbs_cho_mua_2026_12_04, invest_tickers_bmp_tcbs_cho_mua_2026_12_08 [EXTRACTED 1.00]
- **TCBS báo cáo giá hàng hoá tháng 11/2026: nhận định DN niêm yết (2026-12-07)** — invest_tickers_bsr_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpm_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpr_tcbs_dang_theo_doi_2026_12_07, invest_tickers_hvn_tcbs_hap_dan_2026_12_07, invest_tickers_vjc_tcbs_trung_lap_2026_12_07 [EXTRACTED 1.00]
- **TCBS Luật Điện lực sửa đổi 2026: xếp hạng tác động (2026-12-04)** — invest_tickers_geg_tcbs_luat_dien_luc_2026_12_04, invest_tickers_pvs_tcbs_luat_dien_luc_2026_12_04 [EXTRACTED 1.00]
- **TCBS Outlook 2027 ticker views** — invest_tickers_bsr_outlook_2027, invest_tickers_gas_outlook_2027, invest_tickers_pvs_outlook_2027 [EXTRACTED 1.00]
- **TCBS Wait-to-Buy Recommendations** — invest_tickers_ntp_tcbs_wait_to_buy, invest_tickers_pvd_tcbs_wait_to_buy, invest_tickers_vsc_tcbs_wait_to_buy [EXTRACTED 1.00]
- **Agent Safety Controls (sandbox, monitor, approval, harness)** — ai_sources_the_batch_2026_10_30_agent_sandboxing_least_privilege, ai_sources_the_batch_2026_10_30_reasoning_monitor, ai_sources_the_batch_2026_11_13_human_approval_gate, ai_sources_the_batch_2026_11_13_openworker_harness_sdk, ai_sources_the_batch_2026_11_13_agent_harness [INFERRED 0.85]
- **TCBS chemical sector Q3/2026 stock ratings** — invest_daily_2026_11_2026_11_25_chemical_sector_q3_report, invest_tickers_ddv_negative_chem_rating [INFERRED 0.95]
- **Dream Consolidation Pipeline (capture -> log -> dream -> notes/index/hot -> archive)** — tools_capture, _claude_agents_dreamer_dreamer_agent, claude_skills_dream_scripts_read_today, claude_skills_dream_scripts_dream, index_notes_index, hot_hot_md [INFERRED 0.95]
- **MSCI Frontier Markets Q4/2026 index exclusions** — invest_daily_2026_11_2026_11_12_msci_fm_q4_2026_review, invest_tickers_fts_msci_fm_exclusion [INFERRED 0.95]

## Communities (58 total, 8 thin omitted)

### Community 0 - "Graphify Hook and Tooling Scripts"
Cohesion: 0.06
Nodes (46): main(), rel(), after_colon(), build(), canon(), checks(), pct_check(), close() (+38 more)

### Community 1 - "Daily Notes Oct 2026"
Cohesion: 0.05
Nodes (40): Dreamer Agent, Dream Skill, Proposals for knowledge/, Log: deploys will go out Tuesday 9am, Log: check monitor every morning, Log: pefima data sync every Monday, Log: not deploy prod on Monday, action_problems() (+32 more)

### Community 2 - "Daily Notes Early Dec 2026"
Cohesion: 0.05
Nodes (50): ai/ domain, dream skill, ingest-tcbs and ingest-mbs skills, invest/ domain, market-daily.csv data format, remember X -> capture.py rule, second-brain CLAUDE.md, TCBS Outlook 2027 - Báo cáo Chiến lược đầu tư 'Vững danh mục, bền tăng trưởng' (+42 more)

### Community 3 - "Dream Script Internals"
Cohesion: 0.06
Nodes (49): TCBS: Wait to Buy DDV (2026-10-26), TCBS chemical sector report Q3/2026, 2026-12-01 Daily, BCM góp thêm 470,4 tỷ tăng vốn VSIP, PMI sản xuất Trung Quốc tháng 11 (51,6), VJC tranh chấp ~251,6 triệu USD với FW Aviation, 2026-12-02 Daily, BAF chào bán 40,5 triệu cp cho cổ đông hiện hữu (608 tỷ) (+41 more)

### Community 4 - "Daily Notes Late Oct-Nov 2026"
Cohesion: 0.06
Nodes (48): CPI Oct +5.09% YoY Release, Daily 2026-11-03: VN-Index 1,699.62 (-0.65%), DPR 14% Cash Dividend and 1:1 Bonus Share, Amended Electricity Law Discussion, TCBS: Wait to Buy SSI (2026-11-03), VN-Index Loses 1,700, Daily 2026-11-10, HVN-ANA Holdings joint venture framework (+40 more)

### Community 5 - "AI Newsletter Concepts"
Cohesion: 0.06
Nodes (46): NHNN directive to cut deposit and lending rates, NHNN spot USD purchases at 25,500 VND/USD, Tàu chở dầu cháy ngoài khơi Fujairah và eo Hormuz (4–5/12), 2026-12-08 (Thứ Ba), Giá PVC giao ngay Trung Quốc (5.025 CNY/tấn, −16% từ đỉnh), MSR tạm ứng cổ tức tiền 27,5% (chốt 18/12), Báo cáo sự kiện TCBS: Đường sắt tốc độ cao Bắc–Nam cập nhật tiến độ (chưa fetch), Khối ngoại bán ròng 1.990 tỷ ngày 8/12, chủ yếu MCH qua thoả thuận (+38 more)

### Community 6 - "Dreamer and Agent Routing"
Cohesion: 0.07
Nodes (37): 2026-12-11 (Thứ Sáu), BIDV chào bán 8.000 tỷ trái phiếu đợt 1, Brent giảm sau nghị quyết chiến sự Iran tại Hạ viện Mỹ, DGC nâng công suất dự án Hoá chất Đức Giang Nghi Sơn, HDB thành lập HDBank Global (vốn 3.000 tỷ), Khối ngoại bán ròng 734,7 tỷ, phiên thứ hai liên tiếp, Quốc tế: vàng −4,42%, DXY −1,00%, Nasdaq −3,03%, MBS (sáng 11/12): phiên 10/12 VN-Index 1.672,03 (+29 more)

### Community 7 - "Daily Notes Oct 27 Banks"
Cohesion: 0.08
Nodes (35): Daily 2026-11-04, HFIC divestment of 8.48M EIB shares, FPT chip testing and packaging plant (Yên Phong II-C), TCBS: Chờ mua PVD (2026-11-04), CII BOT Toll Collection Rights (~15,000bn), CII (Ho Chi Minh City Infrastructure Investment), CII Group Raises PC1 Stake to 15.39%, CII Convertible Bond Dilution (5,218bn, conversion 11,500d) (+27 more)

### Community 8 - "Daily Notes Nov 23 Real Estate"
Cohesion: 0.17
Nodes (14): already(), append(), Brief, one(), daily_rel(), dm(), dmy(), link() (+6 more)

### Community 9 - "Daily 2026-12-11"
Cohesion: 0.10
Nodes (27): TCBS cash-stock allocation 06/11 (70-80% stocks), Daily 2026-11-06, GDA listing on HoSE from 12/11, TCBS Vietnam macro 10M/2026 report, TCBS whole-market earnings report Q3/2026, TCBS: Nắm giữ VHM (2026-11-06), Earnings Growth Concentration (ex-VIC/VHM only +22.4%), Theme: Market-wide Earnings (quarterly) (+19 more)

### Community 10 - "Real Estate and Ports Q3 Results"
Cohesion: 0.11
Nodes (24): Daily 2026-11-23, TCBS: Chờ mua DHA (2026-11-23), Record USD/VND central rate (25,668), TCBS report: SHB Q3/2026 results, S&P 500 enters correction (20/11), TCBS report: VEA for dividend portfolio, DHA, FiCO near 25% mandatory tender offer threshold (+16 more)

### Community 11 - "MBS Write Notes Script"
Cohesion: 0.09
Nodes (25): 2026-12-10 (Thứ Năm), ADB nâng dự báo ASEAN, Việt Nam dẫn đầu 9%; World Bank: tăng trưởng cao nhất 3 thập kỷ, Nhóm CII tăng sở hữu PC1 lên 15,39%, FOMC tăng lãi suất 0,25 điểm % lên 4–4,25% (12/2026), HHV giảm 20 triệu cp trong phương án chào bán riêng lẻ, Thủ tướng: hoàn tất đàm phán thương mại với Mỹ, chuẩn bị công bố kết quả, Khối ngoại mua ròng phiên 9/12: MBS 407,0 tỷ vs TCBS 405,4 tỷ, Moody's nâng hạng tín nhiệm BIDV lên mức cao nhất Việt Nam (+17 more)

### Community 12 - "Daily Notes Nov 4 and Nov 25"
Cohesion: 0.17
Nodes (19): Cái Mép Hạ container port (Vingroup-led consortium), Eo Hormuz gần như đóng, Cụm cảng Lạch Huyện (HTIT), Hết hiệu ứng nền tăng 10% giá bốc dỡ từ 02/2027, Ngành Cảng biển – Vận tải biển, Báo cáo sự kiện TCBS: Thuế 301 tác động cảng biển ở mức có thể kiểm soát, Tàu container quay lại Suez, Cước tàu dầu định hạn (+11 more)

### Community 13 - "Daily 2026-12-01"
Cohesion: 0.14
Nodes (18): US AI stock selloff (Nasdaq -5.52%, 5/11), PNJ unable to fully honor T+120 cash buyback policy, Daily 2026-11-25, TCBS report: DGW Q3/2026 results, PNJ independent board members resign, TCBS port & shipping sector report Q3/2026, Foreign net selling -5,674 bn (mostly VIC block trades), TCBS: Chờ mua VSC (2026-11-25) (+10 more)

### Community 14 - "Daily 2026-12-10"
Cohesion: 0.14
Nodes (18): Daily 2026-11-12, MSCI Frontier Markets Q4/2026 review (effective 1/12/2026), DIG hạ đòn bẩy mạnh: dư nợ 1.265 tỷ (−43,5%), vay/VCSH 0,12, DIG: DIC Corp, DIG bị loại khỏi MSCI Frontier Markets Index (hiệu lực 1/12/2026), VanEck Vietnam ETF dự kiến bán FTS, HSG, DIG cuối năm 2026, TCBS: Chờ mua DPM (2026-11-12), TCBS: DPM trung lập (báo cáo hoá chất 2026-11-25) (+10 more)

### Community 15 - "Ingest-MBS Skill"
Cohesion: 0.14
Nodes (16): ingest-mbs SKILL.md, Append ## MBS (sáng DD/MM) Section to Existing Daily, Per-date Brief JSON ($OUT/<date>.json), Diacritic/OCR Typo Fixes in Review, Do Not Open Images Unless REVIEW, Idempotent Note Writing (skip existing MBS entry), inbox/mbs/, inbox/_processed/mbs/ (+8 more)

### Community 16 - "Macro Theme Routing"
Cohesion: 0.18
Nodes (16): Daily 2026-10-27: VN-Index 1,761.87 (-0.10%), Fed Meeting 27-28 Oct 2026, TCBS: Wait to Buy FMC (2026-10-27), OCB Q3/2026 Pre-tax Profit >1,653 bn, 2026-12-04 (Thứ Sáu), Moody's nâng xếp hạng rủi ro đối tác OCB lên Ba2, Cơ chế giá công suất (kèm Qc), Luật Điện lực (sửa đổi) 2026 (giá công suất, khoá giá trúng thầu; hiệu lực 01/06/2027) (+8 more)

### Community 17 - "Macro and Banking Policy"
Cohesion: 0.14
Nodes (14): TCBS: sự kiện FDI 11T2026, IDC tác động Tích cực (2026-12-10), IDC, Cho thuê đất KCN (IDC), TCBS Outlook 2027: ngành BĐS khu công nghiệp Tích cực, IDC đại diện, IDC KQKD Q3/2026: LNST mẹ 493 tỷ (−41,5%), TCBS: Nắm giữ IDC (2026-11-30), TCBS: sự kiện FDI 11T2026, VGC tác động Tích cực (2026-12-10), Động lực VGC: cho thuê KCN và kính có lãi trở lại (+6 more)

### Community 18 - "CII Infrastructure Group"
Cohesion: 0.17
Nodes (9): Ahia et al. (2023), CLEAR (Coalition for Language Equity in AI Research), FLORES-200, Petrov et al. (NeurIPS 2023), AI Engineering Skills Map, LatentMAS, StateBridge (hidden-state agent messaging), The Batch 2026-11-27 (+1 more)

### Community 19 - "IDC Industrial Parks"
Cohesion: 0.17
Nodes (13): MWG Q3/2026 Net Profit >3,500 bn, Định giá ngành bán lẻ P/E 11,7x (MWG, MSN, FRT), E-commerce ~11% of Retail Sales, Giảm 2% VAT đến 31/12/2026, chưa có quyết định gia hạn, Listed Retail Chain Margin Resilience, TCBS: MWG and MSN Attractive (2026-10-23), TCBS Outlook 2027: bán lẻ Tích cực (tăng thực 7–8%), Theme: E-commerce vs Listed Retail Chains (+5 more)

### Community 20 - "Repo Structure Conventions"
Cohesion: 0.18
Nodes (13): 2026-11-30 Daily, BID phát hành ~1,4 tỷ cp trả cổ tức (chốt 9/12), OPEC+ lùi quyết định hạn ngạch 2027, VN-Index dưới MA50 nhiều phiên liên tiếp, Giá dầu Brent tăng lên ~95 USD/thùng, BVH, Hoàn nhập dự phòng lãi cam kết (BVH), TCBS: Hấp dẫn để đầu tư BVH (2026-11-30) (+5 more)

### Community 21 - "Daily Notes Nov 3"
Cohesion: 0.24
Nodes (13): Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất), Ba kịch bản Hiệp định (ký 70% / chậm 25% / áp tối đa 5%), Hiệp định Thương mại đối ứng Việt Nam – Mỹ (hoàn tất đàm phán 9/12/2026), Lịch Mục 301: góp ý 5/1, điều trần 25/1, SHTT 28/2, quyết định 11/3/2027, Thuế Mục 232 (loại trừ khỏi thuế Mục 301 mới), Điều tra Mục 301 về sở hữu trí tuệ (hạn 28/2/2027), Đối thủ (Thái Lan, Malaysia, Indonesia, Campuchia, Bangladesh) bị đề xuất 18%, Tác động Mục 301 lên cảng biển (GMD, Gemalink) ở mức kiểm soát được (+5 more)

### Community 22 - "TCBS Allocation Nov 6"
Cohesion: 0.27
Nodes (7): DeepSeek-V4.1-Flash, Gemini 3.8 Live, GLM-5.3 Open-weights Cyber Capability, The Batch 2026-10-02: AI Cybersecurity Abilities, Xiaomi MiMo-V2.6, YOCO Cross-layer KV Cache Sharing, Agents Escaping Test Environments (ExploitGym / Hugging Face incident)

### Community 23 - "Daily 2026-11-30 Oil and Banks"
Cohesion: 0.20
Nodes (12): BSR raises 2026 profit plan to ~18,600 bn, Daily 2026-11-09, QĐ 2409/QĐ-NHNN banking modernization plan to 2030, BSR: Lọc hóa dầu Bình Sơn, Biên lọc dầu tăng sau gián đoạn Hormuz, TCBS Outlook 2027: ngành Dầu khí Thận trọng, BSR đại diện (LNST 2027 -12,1%), Lọc dầu, xăng dầu (BSR, PLX) nhóm nên tránh (phân bổ TCBS 04/12), BSR nâng kế hoạch LNST 2026 lên ~18.600 tỷ (gấp 8,6 lần) (+4 more)

### Community 24 - "Daily 2026-12-07 Commodities"
Cohesion: 0.23
Nodes (12): 2026-12-03 (Thứ Năm), TCB hoàn tất vay hợp vốn quốc tế 1,45 tỷ USD, TCBS: Tiếp tục nắm giữ HHV, vùng ~8.800 đ hợp lý tích luỹ (2026-12-03), Đánh giá nhanh cuộc họp Fed ngày 09/12, Báo cáo sự kiện TCBS: Sân bay Long Thành lùi thời điểm khai thác (chưa fetch), Phân bổ Tiền mặt - Cổ phiếu 11/12/2026, Báo cáo phân tích, Báo cáo 1-click (static.tcbs.com.vn/oneclick) (+4 more)

### Community 25 - "Ingest-TCBS Note Formats"
Cohesion: 0.25
Nodes (5): AREX Research Agent, Gemini 4 Argon MuJoCo Simulation from Images, Genie 4 World Model, The Batch 2026-11-06: Anthropic IPO, Gemini 4 Carbon, Genie 4, VISTA Visual Context Engineering Agent

### Community 26 - "Daily 2026-12-04 Securities"
Cohesion: 0.29
Nodes (6): AI Search vs Traditional Search Ads War, GPT-6 Cyber (948 Linux kernel vulns), LLM Editing Neural Network Weights, OpenWorker Harness SDK, READ Agentic Document Retrieval, The Batch 2026-11-13: GPT-6 Cyber, LLM Search, Weight Editing, Agentic Retrieval

### Community 27 - "Electricity Sector"
Cohesion: 0.20
Nodes (8): ingest-tcbs note-formats.md, market-daily.csv row format, Daily note template, New ticker file header template, TCBS 1-click header line format, reports/index row format, Theme entry template, Ticker entry template

### Community 28 - "Foreign Flows and Blue Chips"
Cohesion: 0.24
Nodes (11): Daily 2026-11-05, DPM raises 2026 profit plan to 1,445 bn, Draft decree replacing ND 83/2014 on petroleum pricing, Slow NSTW disbursement for national target programs (8.73%), TCBS: Nắm giữ PVT (2026-11-05), DPM: Đạm Phú Mỹ, DPM nâng kế hoạch LNST 2026 lên 1.445 tỷ, TCBS Outlook 2027: ngành Dầu khí Thận trọng, rủi ro cước tàu 2027 (PVT) (+3 more)

### Community 29 - "Cadivi and GEE"
Cohesion: 0.27
Nodes (8): Antigravity Orchestrator, Claude Code Advisor, Codex Subagents, Sakana Fugu, Antigravity Orchestrator, Gemini 4 Carbon, Gemini 4 Hydrogen, Gemini 4 Neon

### Community 30 - "Daily Nov 10 Power and Japan"
Cohesion: 0.22
Nodes (10): Daily 2026-10-30: VN-Index 1,741.62 (-0.80%), TCBS: Wait to Buy PVS (2026-10-30), 10-month Trade Turnover ~1,010.6 bn USD, VHM Q3/2026 Net Profit 23,021 bn (+419%), Chuỗi dự án Lô B – Ô Môn (PVS EPC, khí đầu 8/2027), Chuyên đề OPEC+: PVD, PVS phản ứng mạnh nhất khi Brent tăng (2026-12-08), TCBS Outlook 2027: ngành Dầu khí Thận trọng, PVS đại diện, PVS: PTSC (+2 more)

### Community 31 - "DXG Real Estate"
Cohesion: 0.22
Nodes (10): Foreign investors net selling (7th session), TCB (Techcombank), VIC (Vingroup), VNM, Cổ tức đợt 2/2026 VNM 15%, Giá sữa nguyên liệu, Quỹ Kenno Vietnam Fund mua thêm VNM (2026-12-11), Lãi liên doanh, liên kết (VNM) (+2 more)

### Community 32 - "Daily Oct 30 PVS"
Cohesion: 0.22
Nodes (10): VCB chào bán riêng lẻ 357,7 triệu cp (Mizuho lên 16,5%), 2026-12-09 (Thứ Tư), CMG cổ tức 2025 bằng cổ phiếu tỷ lệ 100:10, MBB kết thúc chào bán riêng lẻ 199,88 triệu cp, Báo cáo TCBS Ba luật bất động sản 2026: Ít điểm mới, siết kỷ luật triển khai, Luật Đất đai 47/2026/QH16, Luật Kinh doanh BĐS 48/2026/QH16, Luật Nhà ở 56/2026/QH16 (+2 more)

### Community 33 - "Industrial Park FDI"
Cohesion: 0.22
Nodes (10): Báo cáo sự kiện: FDI 11 tháng 2026 và cổ phiếu KCN, Outlook 2027: Xuất khẩu (dệt may, thuỷ sản) Thận trọng; phụ thuộc kết luận Section 301, TCBS: Nhịp hồi dệt may là cơ hội giảm tỷ trọng, trước hết TNG (2026-12-09), Ngành bất động sản khu công nghiệp, Báo cáo sự kiện FDI 11 tháng 2026 và cổ phiếu KCN (TCBS), Becamex BCM chia cổ tức bằng cổ phiếu 14%, Đánh giá tác động cổ phiếu KCN: KBC, VGC, IDC, BCM tích cực; SZC trung tính, FDI thực hiện 11T/2026 26,80 tỷ USD (+13,6%) (+2 more)

### Community 34 - "Graph-Updater Agent"
Cohesion: 0.29
Nodes (10): Ba nguyên tắc TPDN 2027 (≤20% một tổ chức, kỳ hạn <3 năm, tài sản bảo đảm), BIDV chào bán 8.000 tỷ trái phiếu đợt 1 (kế hoạch 20.000 tỷ), 12-month Bond Maturity 271,194 bn (39.7% Real Estate), Average Issuance Rate 9.60% (+233 bps), Corporate Bond Issuance Q3/2026 190,801 bn, Đáo hạn TPDN 2027 ~276 nghìn tỷ, BĐS ~156 nghìn tỷ, đỉnh Q2/2027, Law 76/2025/QH15 Private Placement Tightening, TCBS: khoá lợi suất cao, tiền gửi 12 tháng ~7,5% (Outlook 2027) (+2 more)

### Community 35 - "Asset Allocation Scenarios"
Cohesion: 0.25
Nodes (9): TCBS securities sector update Q3/2026, HCM thành Thành viên bù trừ chung VSDC (mô hình CCP), Báo cáo TCBS Cập nhật ngành Chứng khoán Q3/2026, Dư nợ margin kỷ lục (459.955 tỷ Q3/2026), Dự thảo sửa đổi Thông tư 121 (cho vay ký quỹ ≤200% VCSH; trái phiếu một tổ chức ≤15%), Ngành Chứng khoán (công ty chứng khoán), TCBS: MBS và SSI đáng chú ý (2026-11-05), TCBS: Dự thảo TT121 "Trung tính" với ngành chứng khoán (2026-12-04) (+1 more)

### Community 36 - "Macro Growth and OMO"
Cohesion: 0.25
Nodes (8): TCBS residential real estate update Q3/2026, Amended Real Estate Business Law (effective 1/7/2027), Quan điểm 10 ngành 2027, Vay nợ ngành BĐS Nhà ở Q3/2026, Báo cáo TCBS Ngành BĐS nhà ở Q3/2026, Ngành Bất động sản nhà ở, Outlook 2027: BĐS dân cư Trung lập; ~156 nghìn tỷ TPDN BĐS đáo hạn 2027, TCBS: Cân nhắc TCH, KDH, NLG (định giá rẻ) và VHM (quỹ đất lớn) (2026-11-12)

### Community 37 - "MCP Config"
Cohesion: 0.33
Nodes (9): Daily 2026-11-26 (TCBS Cơ hội đầu tư), TCBS (Techcom Securities), VN-Index -3.42% sell-off (1,629.68), VN-Index technicals (below MA50, support ~1,600), ACV: Tổng công ty Cảng hàng không Việt Nam, Long Thành lùi khai thác giai đoạn 1 sang 2027–2028, ACV KQKD Q3/2026: LNST 2.083 tỷ (−35,1%), Rủi ro ACV: tiền gửi giảm một nửa, FCF 9 tháng âm 4.928 tỷ (+1 more)

### Community 38 - "MBS CSV Rule"
Cohesion: 0.22
Nodes (9): Dự án bến cảng container Cái Mép Hạ (Vingroup), VHM vay nợ: dư nợ 240.622 tỷ (+64,4%), đánh giá Vững, VHM lập công ty con MV3 (3.656,5 tỷ), TCBS Outlook 2027: ngành BĐS dân cư Trung lập, VHM đại diện (VIC+VHM 40,7% LNST tăng thêm), VHM KQKD Q3/2026: LNST 23.021 tỷ (+419%), Rủi ro VHM: ~61% doanh số là bán buôn, phụ thuộc thời điểm bàn giao, VHM bác tin giãn tiến độ dự án (2026-12-03), TCBS: VHM hưởng lợi TB–CAO từ ba luật BĐS 2026 (2026-12-09) (+1 more)

### Community 39 - "MBS Privacy Rule"
Cohesion: 0.32
Nodes (6): Calls to Slow AI (Pacing the frontier), AI Text Detectors (Pangram) and False Positives, Reasoning Monitor for Agents, Statistical Text Watermark (EU AI Act), The Batch 2026-10-30: Halloween AI Fears, Anthropic IPO (S-1 filing)

### Community 40 - "MBS Ticker Rule"
Cohesion: 0.29
Nodes (8): HHV BOT Toll Revenue (Cu Mong, Bac Giang-Lang Son), Deo Ca Group, HHV Share Dilution Risk (charter capital 4,974 -> 6,320bn), HHV (Deo Ca Transport Infrastructure), New Expressways (Dong Dang-Tra Linh, Huu Nghi-Chi Lang), TCBS Outlook 2027: ngành Xây dựng và đầu tư công Tích cực, HHV đại diện, HHV Cuts Private Placement by 20m Shares, TCBS HHV Q3/2026 Update (continue holding, accumulate ~8,800d)

### Community 41 - "CRLF Restamp Rule"
Cohesion: 0.33
Nodes (7): Daily 2026-10-23: VN-Index 1,774.15 (+0.77%), KDH 13,500 bn VietinBank Loan for BT Projects, VN-Index Reclaims MA50, TCBS: Hold VPB (2026-10-23), VPB asset quality risk (NPL 3.1%, group-2 3.6%), VPB TCBS Hold (2026-10-23), VPB – VPBank

### Community 42 - "No Overwrite Rule"
Cohesion: 0.33
Nodes (7): Daily 2026-10-26: VN-Index 1,763.55 (-0.60%), SBV Extra Credit Quota for 35 Key Projects, VIC 230bn Won International Bond at 8%, Foreign net selling of VIC (5,674bn put-through 25/11), VIC 230bn KRW international bond (8%, 3y), TCBS Outlook 2027: vai trò VIC trong thị trường 2026 (+35,6% YTD, VIC+VHM 40,7% LNST tăng thêm), VIC – Vingroup

### Community 43 - "PNJ MSCI Frontier"
Cohesion: 0.33
Nodes (7): Daily 2026-10-28: VN-Index 1,766.65 (+0.27%), Plan to Cut Retail Power Price and Fuel Excise Tax (11/2026-03/2027), TCBS: Wait to Buy SCS (2026-10-28), Amended Securities Law Discussion, Long Thanh airport, SCS – Saigon Cargo Service, SCS TCBS Wait to buy (2026-10-28)

### Community 44 - "Second Brain Root"
Cohesion: 0.29
Nodes (7): Việt Nam hoàn tất đàm phán Hiệp định Thương mại đối ứng với Mỹ, Ngành Dệt may, Báo cáo TCBS Ngành Dệt may – Cập nhật KQKD Q3/2026, Hệ Vinatex (VGT, HTG, PPH), TCBS: Dệt may thận trọng chờ quyết định thuế quan; VGT, MSH, TNG khả quan nếu thuế thuận lợi (2026-12-01), Nhóm nên tránh: Dệt may (TNG, TCM), Lọc dầu – xăng dầu (BSR, PLX), TCBS: Dệt may thận trọng chờ quyết định thuế quan (2026-12-01)

### Community 45 - "Community 45"
Cohesion: 0.29
Nodes (7): DXG vay nợ Q3/2026: dư nợ 5.576 tỷ, vay/VCSH 0,26, đánh giá Vững, DXG: Bluemarq Group (Đất Xanh), DXG KQKD Q3/2026: LNST mẹ 15 tỷ (−83,6%), quý yếu nhất 11 quý, Rủi ro DXG: dòng tiền 9 tháng âm ~1.837 tỷ, phải thu 14.589 tỷ, TCBS: DXG không khuyến nghị, P/B ~0,9 (2026-11-30), TCBS: DXG hưởng lợi TRUNG BÌNH từ ba luật BĐS 2026 (2026-12-09), Dự án The Privé (bàn giao 2027)

### Community 46 - "Community 46"
Cohesion: 0.40
Nodes (5): GGUF Format, llama.cpp 1.0, LM Studio, Ollama, Quantization

### Community 47 - "Community 47"
Cohesion: 0.40
Nodes (5): Masan raised 2026 plan (NPAT 10,000–11,500bn), MSN – Masan Group, TCBS Outlook 2027: ngành Bán lẻ và tiêu dùng Tích cực, MSN đại diện, MSN TCBS attractive opportunity (2026-10-23), WinCommerce

### Community 48 - "Community 48"
Cohesion: 0.40
Nodes (5): Nhóm CII tăng sở hữu PC1 lên 15,39%, Revised Electricity Law 2026 - Medium Indirect Impact on PC1, PC1 Removed from MSCI Frontier Markets Index (eff. 1/12/2026), TCBS Outlook 2027: ngành Điện và năng lượng Tích cực, PC1 đại diện, PC1 (PC1 Group)

### Community 49 - "Community 49"
Cohesion: 0.50
Nodes (4): graph-updater agent, graphify skill (. --update), graphify_stale Stop hook, Sonnet extraction subagents

## Ambiguous Edges - Review These
- `No prod deploys on Monday` → `Pefima data syncs every Monday`  [AMBIGUOUS]
  notes/pefima-sync.md · relation: conceptually_related_to

## Knowledge Gaps
- **281 isolated node(s):** `inbox/_processed/tcbs`, `VN-Index Reclaims MA50`, `Plan to Cut Retail Power Price and Fuel Excise Tax (11/2026-03/2027)`, `Amended Securities Law Discussion`, `TCBS (Techcom Securities)` (+276 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 327 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Báo cáo phân tích` connect `Daily 2026-12-07 Commodities` to `Graphify Hook and Tooling Scripts`, `Daily Notes Early Dec 2026`, `Dream Script Internals`, `Daily Notes Late Oct-Nov 2026`, `AI Newsletter Concepts`, `Daily Notes Oct 27 Banks`, `Daily 2026-12-11`, `Real Estate and Ports Q3 Results`, `MBS Write Notes Script`, `Daily 2026-12-01`, `Daily 2026-12-10`, `Macro Theme Routing`, `Repo Structure Conventions`, `Daily Notes Nov 3`, `Daily 2026-11-30 Oil and Banks`, `Electricity Sector`, `Foreign Flows and Blue Chips`, `Daily Nov 10 Power and Japan`, `DXG Real Estate`, `Daily Oct 30 PVS`, `MCP Config`, `CRLF Restamp Rule`, `No Overwrite Rule`, `PNJ MSCI Frontier`?**
  _High betweenness centrality (0.518) - this node is a cross-community bridge._
- **What connects `inbox/_processed/tcbs`, `VN-Index Reclaims MA50`, `Plan to Cut Retail Power Price and Fuel Excise Tax (11/2026-03/2027)` to the rest of the system?**
  _281 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Graphify Hook and Tooling Scripts` be split into smaller, more focused modules?**
  _Cohesion score 0.05671466353217749 - nodes in this community are weakly interconnected._
- **Why does `ingest-tcbs SKILL.md` connect `Graphify Hook and Tooling Scripts` to `Daily 2026-12-07 Commodities`, `Electricity Sector`?**
  _High betweenness centrality (0.371) - this node is a cross-community bridge._
- **Should `Daily Notes Oct 2026` be split into smaller, more focused modules?**
  _Cohesion score 0.052917232021709636 - nodes in this community are weakly interconnected._
- **Why does `Planner-Executor Model Routing` connect `Cadivi and GEE` to `Daily Notes Oct 2026`, `CII Infrastructure Group`, `Daily 2026-12-04 Securities`, `TCBS Allocation Nov 6`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `No prod deploys on Monday` and `Pefima data syncs every Monday`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._