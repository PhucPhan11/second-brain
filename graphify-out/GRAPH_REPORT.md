# Graph Report - second-brain  (2026-12-11)

## Corpus Check
- 1 files · ~0 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 782 nodes · 1768 edges · 31 communities (28 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 94 edges (avg confidence: 0.84)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ocr_mbs.py
- Ngành Bất động sản nhà ở · Ngành Bất động sản nhà ở
- dream.py
- 2026-12-07 (Thứ Hai)
- ingest-tcbs SKILL.md
- Báo cáo phân tích · 2026-12-01 Daily
- Ngành Cảng biển – Vận tải biển
- 2026-11-30 Daily
- write_notes.py
- Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất)
- PNJ
- Báo cáo phân tích · 2026-12-08 (Thứ Ba)
- Ngành Bất động sản nhà ở · Khuyến nghị phân bổ Tiền mặt
- The Batch 2026-11-27
- Báo cáo phân tích · FPT
- VSC (Viconship) · VSC (Viconship)
- The Batch 2026-10-02: AI Cybersecurity Abilities
- The Batch 2026-11-06: Anthropic IPO, Gemini 4 Carbon, Genie 4
- The Batch 2026-11-13: GPT-6 Cyber, LLM Search, Weight Editing, Agentic Retrieval
- Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · 2026-12-10 (Thứ Năm)
- Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · Vĩ mô Việt Nam (tăng trưởng,
- Planner-Executor Model Routing
- The Batch 2026-10-30: Halloween AI Fears
- Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · Ngành Ngân hàng
- Dòng vốn ngoại và room sở hữu nước ngoài
- VCB (Vietcombank)
- llama.cpp 1.0
- VSC (Viconship) · TCBS EIB Q3/2026 Update (not
- .mcp.json
- PNJ added to MSCI Frontier Markets Index (Q4/2026)
- second-brain

## God Nodes (most connected - your core abstractions)
1. `Báo cáo phân tích` - 111 edges
2. `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá)` - 37 edges
3. `2026-12-10 (Thứ Năm)` - 34 edges
4. `Ngành Bất động sản nhà ở` - 32 edges
5. `Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất)` - 30 edges
6. `2026-11-30 Daily` - 29 edges
7. `2026-12-09 (Thứ Tư)` - 28 edges
8. `2026-12-07 (Thứ Hai)` - 27 edges
9. `2026-12-02 Daily` - 27 edges
10. `2026-12-01 Daily` - 26 edges

## Surprising Connections (you probably didn't know these)
- `VCB Private Placement 357.7m Shares at 49,815d (~17,817bn)` --semantically_similar_to--> `HHV Cuts Private Placement by 20m Shares`  [INFERRED] [semantically similar]
  invest/tickers/VCB.md → invest/tickers/HHV.md
- `Planner-Executor Model Routing` --conceptually_related_to--> `Dreamer Agent`  [INFERRED]
  ai/knowledge/planner-executor.md → .claude/agents/dreamer.md
- `Khối ngoại mua ròng phiên 9/12: MBS 407,0 tỷ vs TCBS 405,4 tỷ` --references--> `invest/data/market-daily.csv`  [INFERRED]
  invest/daily/2026/12/2026-12-10.md → CLAUDE.md
- `inbox/_processed/tcbs` --conceptually_related_to--> `inbox/ raw sources`  [INFERRED]
  .claude/skills/ingest-tcbs/SKILL.md → CLAUDE.md
- `checks()` --implements--> `Integrity Checks (arithmetic, unstable, MISSING, DIFF)`  [INFERRED]
  .claude/skills/ingest-mbs/scripts/ocr_mbs.py → .claude/skills/ingest-mbs/SKILL.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **AI Cyber Capabilities Trend (cheaper, stronger vuln finding)** — ai_sources_the_batch_2026_10_02_glm_5_3_cyber_capability, ai_sources_the_batch_2026_11_27_gemini_4_carbon, ai_sources_the_batch_2026_11_13_gpt_6_cyber, ai_sources_the_batch_2026_10_30_agent_escape_incident [EXTRACTED 1.00]
- **Ba luật BĐS 2026 (hiệu lực 01/07/2027)** — invest_themes_nganh_bat_dong_san_luat_dat_dai_47_2026_qh16, invest_themes_nganh_bat_dong_san_luat_kinh_doanh_bds_48_2026_qh16, invest_themes_nganh_bat_dong_san_luat_nha_o_56_2026_qh16, invest_themes_nganh_bat_dong_san_bao_cao_ba_luat_bds_2026 [EXTRACTED 1.00]
- **MBS ingest flow: inbox images -> OCR JSON -> notes -> processed** — claude_skills_ingest_mbs_skill_inbox_mbs, claude_skills_ingest_mbs_scripts_ocr_mbs, claude_skills_ingest_mbs_skill_brief_json, claude_skills_ingest_mbs_scripts_write_notes, claude_skills_ingest_mbs_skill_inbox_processed_mbs [EXTRACTED 1.00]
- **OCR honesty: two-pass cross-check flags unstable numbers for review** — claude_skills_ingest_mbs_skill_tesseract_ocr, claude_skills_ingest_mbs_skill_pillow_upscaling, claude_skills_ingest_mbs_skill_two_pass_ocr_cross_check, claude_skills_ingest_mbs_skill_unstable_number_check, claude_skills_ingest_mbs_skill_integrity_checks [EXTRACTED 1.00]
- **Hệ sinh thái GELEX (GEL – GEE – VGC)** — invest_tickers_gel_gel, invest_tickers_gee_gee, invest_tickers_vgc_vgc, invest_tickers_gel_gelex_group [EXTRACTED 1.00]
- **Templates mapping to invest/ outputs** — claude_skills_ingest_tcbs_references_note_formats_daily_template, claude_skills_ingest_tcbs_references_note_formats_csv_row_format, claude_skills_ingest_tcbs_references_note_formats_ticker_entry_template, claude_skills_ingest_tcbs_references_note_formats_theme_entry_template, claude_skills_ingest_tcbs_references_note_formats_reports_index_row [EXTRACTED 1.00]
- **ingest-tcbs script pipeline (extract, fetch, check)** — claude_skills_ingest_tcbs_scripts_extract_eml, claude_skills_ingest_tcbs_scripts_fetch_pdfs, claude_skills_ingest_tcbs_scripts_check, claude_skills_ingest_tcbs_skill [EXTRACTED 1.00]
- **Nhóm cổ phiếu KCN (IDC, SIP, VGC)** — invest_tickers_idc_idc, invest_tickers_sip_sip, invest_tickers_vgc_vgc [EXTRACTED 1.00]
- **Local LLM Inference Stack** — ai_sources_the_batch_2026_11_27_llama_cpp, ai_sources_the_batch_2026_11_27_gguf, ai_sources_the_batch_2026_11_27_quantization, ai_sources_the_batch_2026_11_27_ollama, ai_sources_the_batch_2026_11_27_lm_studio [EXTRACTED 1.00]
- **MBS Morning Brief 2026-12-10 Ticker News** — invest_tickers_cii_cii_stake_in_pc1, invest_tickers_eib_viconship_exit, invest_tickers_hhv_private_placement_cut, invest_tickers_ntp_cash_dividend_2026, invest_tickers_pvd_new_rig, invest_tickers_vcb_mb_stake_purchase, invest_tickers_vea_honda_dividend_receivable [EXTRACTED 1.00]
- **Planner-Executor Implementations Across Vendors** — ai_knowledge_planner_executor_antigravity_orchestrator, ai_knowledge_planner_executor_claude_code_advisor, ai_knowledge_planner_executor_codex_subagents, ai_knowledge_planner_executor_sakana_fugu [EXTRACTED 1.00]
- **Cổ phiếu cảng chịu tác động thuế Mục 301 (GMD, VSC)** — invest_tickers_gmd_gmd, invest_tickers_vsc_vsc, invest_themes_us_section_301, invest_themes_nganh_cang_bien_nganh_cang_bien [EXTRACTED 1.00]
- **2026-11-26 TCBS coverage without Buy/Sell/Hold call** — invest_tickers_acv, invest_tickers_vnm [EXTRACTED 1.00]
- **TCBS ba luật BĐS 2026: xếp hạng tác động DN BĐS (2026-12-09)** — invest_tickers_vhm_tcbs_three_laws_impact_2026_12_09, invest_tickers_kdh_tcbs_three_laws_impact_2026_12_09, invest_tickers_nlg_tcbs_three_laws_impact_2026_12_09, invest_tickers_dxg_tcbs_three_laws_impact_2026_12_09, invest_tickers_dig_tcbs_three_laws_impact_2026_12_09, invest_tickers_vgc_tcbs_three_laws_impact_2026_12_09 [EXTRACTED 1.00]
- **TCBS Chờ mua recommendations, 3–9/12/2026** — invest_tickers_plc_tcbs_cho_mua_2026_12_03, invest_tickers_fmc_tcbs_cho_mua_2026_12_04, invest_tickers_bmp_tcbs_cho_mua_2026_12_08 [EXTRACTED 1.00]
- **TCBS báo cáo giá hàng hoá tháng 11/2026: nhận định DN niêm yết (2026-12-07)** — invest_tickers_bsr_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpm_tcbs_kem_kha_quan_2026_12_07, invest_tickers_dpr_tcbs_dang_theo_doi_2026_12_07, invest_tickers_hvn_tcbs_hap_dan_2026_12_07, invest_tickers_vjc_tcbs_trung_lap_2026_12_07 [EXTRACTED 1.00]
- **TCBS Luật Điện lực sửa đổi 2026: xếp hạng tác động (2026-12-04)** — invest_tickers_geg_tcbs_luat_dien_luc_2026_12_04, invest_tickers_pvs_tcbs_luat_dien_luc_2026_12_04 [EXTRACTED 1.00]
- **TCBS e-commerce vs listed retail chains report (2026-10-23)** — invest_tickers_msn_tcbs_attractive_opportunity, invest_tickers_mwg_tcbs_attractive_opportunity, invest_themes_thuong_mai_dien_tu_ban_le_thuong_mai_dien_tu_ban_le [EXTRACTED 1.00]
- **TCBS Wait-to-Buy Recommendations** — invest_tickers_ntp_tcbs_wait_to_buy, invest_tickers_pvd_tcbs_wait_to_buy, invest_tickers_vsc_tcbs_wait_to_buy [EXTRACTED 1.00]
- **Fed tăng lãi suất 12/2026 và tác động lên lãi suất/tỷ giá Việt Nam** — invest_daily_2026_12_2026_12_10_fomc_tang_lai_suat_4_4_25, invest_themes_nganh_ngan_hang_flash_note_tin_dung_lai_suat_t11_2026, invest_themes_vi_mo_viet_nam_nhnn_mua_usd_giao_ngay, invest_themes_nganh_ngan_hang [INFERRED 0.75]
- **Agent Safety Controls (sandbox, monitor, approval, harness)** — ai_sources_the_batch_2026_10_30_agent_sandboxing_least_privilege, ai_sources_the_batch_2026_10_30_reasoning_monitor, ai_sources_the_batch_2026_11_13_human_approval_gate, ai_sources_the_batch_2026_11_13_openworker_harness_sdk, ai_sources_the_batch_2026_11_13_agent_harness [INFERRED 0.85]
- **BOT Infrastructure Stocks: Toll Income vs Leverage and Dilution** — invest_tickers_cii_bot_toll_rights, invest_tickers_cii_high_leverage_risk, invest_tickers_cii_convertible_bond_dilution, invest_tickers_hhv_bot_toll_revenue, invest_tickers_hhv_dilution_risk [INFERRED 0.85]
- **invest/ writing conventions** — claude_tcbs_recommendation_convention, claude_append_only_convention, claude_daily_backlink_convention, claude_full_path_wikilink_convention [INFERRED 0.85]
- **Mục 301 → Hiệp định đối ứng → TCBS đổi quan điểm xuất khẩu/dệt may** — invest_themes_us_section_301_ustr_ket_luan_so_bo_muc_301_35, invest_themes_us_section_301_hiep_dinh_thuong_mai_doi_ung_viet_my, invest_themes_us_section_301_tcbs_xuat_khau_my_theo_doi_2026_12_09, invest_themes_nganh_det_may_tcbs_giam_ty_trong_det_may_khi_hoi_2026_12_09, invest_themes_us_section_301_ba_kich_ban_hiep_dinh_70_25_5 [INFERRED 0.85]
- **TCBS chemical sector Q3/2026 stock ratings** — invest_daily_2026_11_2026_11_25_chemical_sector_q3_report, invest_tickers_ddv_negative_chem_rating [INFERRED 0.95]
- **Dream Consolidation Pipeline (capture -> log -> dream -> notes/index/hot -> archive)** — tools_capture, _claude_agents_dreamer_dreamer_agent, claude_skills_dream_scripts_read_today, claude_skills_dream_scripts_dream, index_notes_index, hot_hot_md [INFERRED 0.95]
- **MSCI Frontier Markets Q4/2026 index exclusions** — invest_daily_2026_11_2026_11_12_msci_fm_q4_2026_review, invest_tickers_fts_msci_fm_exclusion [INFERRED 0.95]

## Communities (31 total, 3 thin omitted)

### Community 0 - "ocr_mbs.py"
Cohesion: 0.05
Nodes (50): main(), rel(), after_colon(), build(), canon(), checks(), pct_check(), close() (+42 more)

### Community 1 - "Ngành Bất động sản nhà ở · Ngành Bất động sản nhà ở"
Cohesion: 0.05
Nodes (86): Daily 2026-10-23: VN-Index 1,774.15 (+0.77%), KDH 13,500 bn VietinBank Loan for BT Projects, VN-Index Reclaims MA50, Daily 2026-10-26: VN-Index 1,763.55 (-0.60%), SBV Extra Credit Quota for 35 Key Projects, VIC 230bn Won International Bond at 8%, Daily 2026-10-28: VN-Index 1,766.65 (+0.27%), MWG Q3/2026 Net Profit >3,500 bn (+78 more)

### Community 2 - "dream.py"
Cohesion: 0.05
Nodes (40): Dreamer Agent, Dream Skill, Proposals for knowledge/, Log: deploys will go out Tuesday 9am, Log: check monitor every morning, Log: pefima data sync every Monday, Log: not deploy prod on Monday, action_problems() (+32 more)

### Community 3 - "2026-12-07 (Thứ Hai)"
Cohesion: 0.06
Nodes (56): TCBS: Wait to Buy DDV (2026-10-26), CPI Oct +5.09% YoY Release, Daily 2026-11-03: VN-Index 1,699.62 (-0.65%), DPR 14% Cash Dividend and 1:1 Bonus Share, Amended Electricity Law Discussion, TCBS: Wait to Buy SSI (2026-11-03), VN-Index Loses 1,700, Daily 2026-11-05 (+48 more)

### Community 4 - "ingest-tcbs SKILL.md"
Cohesion: 0.06
Nodes (29): ai/ domain, ai/knowledge concept notes, ai/sources newsletter summaries, archive/ (dreamed logs), 20 dangling edges limitation, Per-domain ingest skill, graphify knowledge graph (graphify-out/), inbox/ raw sources (+21 more)

### Community 5 - "Báo cáo phân tích · 2026-12-01 Daily"
Cohesion: 0.07
Nodes (46): 2026-12-01 Daily, BCM góp thêm 470,4 tỷ tăng vốn VSIP, PMI sản xuất Trung Quốc tháng 11 (51,6), VJC tranh chấp ~251,6 triệu USD với FW Aviation, 2026-12-04 (Thứ Sáu), Nhóm CII tăng sở hữu PC1 lên 15,39%, Thủ tướng: ban hành Quy hoạch điện VIII trong tháng 12, Ngành Điện (+38 more)

### Community 6 - "Ngành Cảng biển – Vận tải biển"
Cohesion: 0.07
Nodes (44): US AI stock selloff (Nasdaq -5.52%, 5/11), BSR raises 2026 profit plan to ~18,600 bn, Cái Mép Hạ container port (Vingroup-led consortium), Daily 2026-11-09, QĐ 2409/QĐ-NHNN banking modernization plan to 2030, PNJ unable to fully honor T+120 cash buyback policy, Daily 2026-11-25, TCBS report: DGW Q3/2026 results (+36 more)

### Community 7 - "2026-11-30 Daily"
Cohesion: 0.07
Nodes (43): 2026-11-30 Daily, BID phát hành ~1,4 tỷ cp trả cổ tức (chốt 9/12), OPEC+ lùi quyết định hạn ngạch 2027, VN-Index dưới MA50 nhiều phiên liên tiếp, 2026-12-02 Daily, BAF chào bán 40,5 triệu cp cho cổ đông hiện hữu (608 tỷ), Giá dầu Brent tăng lên ~95 USD/thùng, Lợi suất TPCP Mỹ 10 năm 5,054% (+35 more)

### Community 8 - "write_notes.py"
Cohesion: 0.15
Nodes (16): already(), append(), Brief, one(), daily_rel(), dm(), dmy(), link() (+8 more)

### Community 9 - "Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất)"
Cohesion: 0.10
Nodes (34): TCBS: Hold VPB (2026-10-23), Daily 2026-10-27: VN-Index 1,761.87 (-0.10%), Fed Meeting 27-28 Oct 2026, TCBS: Wait to Buy FMC (2026-10-27), OCB Q3/2026 Pre-tax Profit >1,653 bn, TCBS cash-stock allocation 06/11 (70-80% stocks), Thủ tướng: hoàn tất đàm phán thương mại với Mỹ, chuẩn bị công bố kết quả, Ngành Dệt may (+26 more)

### Community 10 - "PNJ"
Cohesion: 0.10
Nodes (27): Daily 2026-11-23, TCBS: Chờ mua DHA (2026-11-23), Amended Real Estate Business Law (effective 1/7/2027), Record USD/VND central rate (25,668), TCBS report: SHB Q3/2026 results, S&P 500 enters correction (20/11), TCBS report: VEA for dividend portfolio, VEA: 1.855 tỷ cổ tức chưa thu từ Honda Việt Nam (+19 more)

### Community 11 - "Báo cáo phân tích · 2026-12-08 (Thứ Ba)"
Cohesion: 0.13
Nodes (27): Daily 2026-10-30: VN-Index 1,741.62 (-0.80%), TCBS: Wait to Buy PVS (2026-10-30), 10-month Trade Turnover ~1,010.6 bn USD, VHM Q3/2026 Net Profit 23,021 bn (+419%), TCBS: Nắm giữ PVT (2026-11-05), Tàu chở dầu cháy ngoài khơi Fujairah và eo Hormuz (4–5/12), 2026-12-08 (Thứ Ba), Giá PVC giao ngay Trung Quốc (5.025 CNY/tấn, −16% từ đỉnh) (+19 more)

### Community 12 - "Ngành Bất động sản nhà ở · Khuyến nghị phân bổ Tiền mặt"
Cohesion: 0.10
Nodes (27): Daily 2026-11-26 (TCBS Cơ hội đầu tư), Foreign investors net selling (7th session), TCB (Techcombank), TCBS (Techcom Securities), VIC (Vingroup), VN-Index -3.42% sell-off (1,629.68), VN-Index technicals (below MA50, support ~1,600), 2026-12-03 (Thứ Năm) (+19 more)

### Community 13 - "The Batch 2026-11-27"
Cohesion: 0.17
Nodes (9): Ahia et al. (2023), CLEAR (Coalition for Language Equity in AI Research), FLORES-200, Petrov et al. (NeurIPS 2023), AI Engineering Skills Map, LatentMAS, StateBridge (hidden-state agent messaging), The Batch 2026-11-27 (+1 more)

### Community 14 - "Báo cáo phân tích · FPT"
Cohesion: 0.19
Nodes (13): Daily 2026-11-04, HFIC divestment of 8.48M EIB shares, FPT chip testing and packaging plant (Yên Phong II-C), TCBS: Chờ mua PVD (2026-11-04), PV Drilling sắp đón giàn khoan mới, lợi nhuận tăng tốc 2 năm tới, FPT chip testing & packaging plant (300M chips/yr), Persistent foreign net selling of FPT, FPT (+5 more)

### Community 15 - "VSC (Viconship) · VSC (Viconship)"
Cohesion: 0.24
Nodes (13): Viconship (VSC) rời nhóm cổ đông lớn Eximbank (EIB), TCBS: EIB chưa phải cơ hội đầu tư hấp dẫn (2026-11-30), EIB (Eximbank), HFIC Sells 8.48m EIB Shares, Viconship Exits Major Shareholder Group at Eximbank, VSC Stake in Hai An (HAH) 17.68%, Hai Phong Port Competition (Lach Huyen, 16.5% share), VSC High Leverage (debt 1.16x equity) (+5 more)

### Community 16 - "The Batch 2026-10-02: AI Cybersecurity Abilities"
Cohesion: 0.27
Nodes (7): DeepSeek-V4.1-Flash, Gemini 3.8 Live, GLM-5.3 Open-weights Cyber Capability, The Batch 2026-10-02: AI Cybersecurity Abilities, Xiaomi MiMo-V2.6, YOCO Cross-layer KV Cache Sharing, Agents Escaping Test Environments (ExploitGym / Hugging Face incident)

### Community 17 - "The Batch 2026-11-06: Anthropic IPO, Gemini 4 Carbon, Genie 4"
Cohesion: 0.25
Nodes (5): AREX Research Agent, Gemini 4 Argon MuJoCo Simulation from Images, Genie 4 World Model, The Batch 2026-11-06: Anthropic IPO, Gemini 4 Carbon, Genie 4, VISTA Visual Context Engineering Agent

### Community 18 - "The Batch 2026-11-13: GPT-6 Cyber, LLM Search, Weight Editing, Agentic Retrieval"
Cohesion: 0.29
Nodes (6): AI Search vs Traditional Search Ads War, GPT-6 Cyber (948 Linux kernel vulns), LLM Editing Neural Network Weights, OpenWorker Harness SDK, READ Agentic Document Retrieval, The Batch 2026-11-13: GPT-6 Cyber, LLM Search, Weight Editing, Agentic Retrieval

### Community 19 - "Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · 2026-12-10 (Thứ Năm)"
Cohesion: 0.24
Nodes (11): ingest-mbs SKILL.md, inbox/mbs/, inbox/_processed/mbs/, MBS Morning Brief Images (Tổng hợp thông tin sáng), 2026-12-10 (Thứ Năm), HHV giảm 20 triệu cp trong phương án chào bán riêng lẻ, Nợ toàn cầu kỷ lục 372.000 tỷ USD; bong bóng AI tăng rủi ro tín dụng, NTP lãi kỷ lục, sắp chi hơn nghìn tỷ trả cổ tức (+3 more)

### Community 20 - "Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · Vĩ mô Việt Nam (tăng trưởng,"
Cohesion: 0.24
Nodes (11): NHNN directive to cut deposit and lending rates, TCBS Vietnam macro 10M/2026 report, NHNN spot USD purchases at 25,500 VND/USD, ADB nâng dự báo ASEAN, Việt Nam dẫn đầu 9%; World Bank: tăng trưởng cao nhất 3 thập kỷ, Báo cáo TCBS Vĩ mô 10 tháng 2026 – tác động thị trường vốn, Báo cáo TCBS Cập nhật vĩ mô 11 tháng 2026, CPI tháng 11/2026 (+3,14% YoY, bình quân 11T 4,44%), NHNN hút ròng 11.218,4 tỷ qua OMO (tuần 30/11–4/12) (+3 more)

### Community 21 - "Planner-Executor Model Routing"
Cohesion: 0.27
Nodes (8): Antigravity Orchestrator, Claude Code Advisor, Codex Subagents, Sakana Fugu, Antigravity Orchestrator, Gemini 4 Carbon, Gemini 4 Hydrogen, Gemini 4 Neon

### Community 22 - "The Batch 2026-10-30: Halloween AI Fears"
Cohesion: 0.32
Nodes (6): Calls to Slow AI (Pacing the frontier), AI Text Detectors (Pangram) and False Positives, Reasoning Monitor for Agents, Statistical Text Watermark (EU AI Act), The Batch 2026-10-30: Halloween AI Fears, Anthropic IPO (S-1 filing)

### Community 23 - "Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · Ngành Ngân hàng"
Cohesion: 0.39
Nodes (8): FOMC tăng lãi suất 0,25 điểm % lên 4–4,25% (12/2026), Moody's nâng hạng tín nhiệm BIDV lên mức cao nhất Việt Nam, Ngành Ngân hàng, Flash note TCBS Tín dụng & Lãi suất ngân hàng T11/2026, Moody's nâng hạng 13 ngân hàng Việt Nam (30/11/2026), Tín dụng đến cuối tháng 11/2026 +14,4%, Moody's nâng hạng tín nhiệm Việt Nam Ba2 → Ba1 (27/11/2026), Nghị quyết 418/NQ-CP (GDP ≥10%, lạm phát ~4,5%)

### Community 24 - "Dòng vốn ngoại và room sở hữu nước ngoài"
Cohesion: 0.36
Nodes (8): Khối ngoại mua ròng phiên 9/12: MBS 407,0 tỷ vs TCBS 405,4 tỷ, Tự doanh mua ròng 159,54 tỷ phiên 9/12, Dòng vốn ngoại và room sở hữu nước ngoài, Khối ngoại bán ròng 1.990 tỷ ngày 8/12, chủ yếu MCH qua thoả thuận, Báo cáo FFRM Dòng vốn ngoại và bản đồ room tháng 11/2026 (TCBS), FTSE nâng hạng đợt 2 (22/3/2027, ~8.642 tỷ), Luỹ kế khối ngoại bán ròng HoSE 2026 (−137.368,6 tỷ đến 9/12), Thanh khoản thị trường yếu Q4/2026

### Community 25 - "VCB (Vietcombank)"
Cohesion: 0.40
Nodes (6): Vietcombank Spends ~700bn Buying MB (MBB) Shares, Mizuho (strategic shareholder, 15% -> 16.5%), VCB Private Placement 357.7m Shares at 49,815d (~17,817bn), SCIC, TCBS: VCB Hold (2026-12-07), VCB (Vietcombank)

### Community 26 - "llama.cpp 1.0"
Cohesion: 0.40
Nodes (5): GGUF Format, llama.cpp 1.0, LM Studio, Ollama, Quantization

### Community 27 - "VSC (Viconship) · TCBS EIB Q3/2026 Update (not"
Cohesion: 0.50
Nodes (4): EIB Foreign Ownership Cap Removed (AGM 14/10), EIB NIM Pressure (1.9% Q3) from Directed Lending Rate Cuts, TCBS EIB Q3/2026 Update (not an attractive opportunity), EIB NPL Sale to VAMC (NPL 3.1% -> 2.6%)

## Ambiguous Edges - Review These
- `No prod deploys on Monday` → `Pefima data syncs every Monday`  [AMBIGUOUS]
  notes/pefima-sync.md · relation: conceptually_related_to

## Knowledge Gaps
- **125 isolated node(s):** `10-month Trade Turnover ~1,010.6 bn USD`, `Draft decree replacing ND 83/2014 on petroleum pricing`, `Slow NSTW disbursement for national target programs (8.73%)`, `BCM góp thêm 470,4 tỷ tăng vốn VSIP`, `PMI sản xuất Trung Quốc tháng 11 (51,6)` (+120 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 173 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Báo cáo phân tích` connect `Ngành Bất động sản nhà ở · Ngành Bất động sản nhà ở` to `2026-12-07 (Thứ Hai)`, `ingest-tcbs SKILL.md`, `Báo cáo phân tích · 2026-12-01 Daily`, `Ngành Cảng biển – Vận tải biển`, `2026-11-30 Daily`, `Thuế Mục 301 của Mỹ với Việt Nam (dư thừa công suất)`, `PNJ`, `Báo cáo phân tích · 2026-12-08 (Thứ Ba)`, `Ngành Bất động sản nhà ở · Khuyến nghị phân bổ Tiền mặt`, `Báo cáo phân tích · FPT`, `VSC (Viconship) · VSC (Viconship)`, `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · Vĩ mô Việt Nam (tăng trưởng,`, `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · Ngành Ngân hàng`, `Dòng vốn ngoại và room sở hữu nước ngoài`, `VCB (Vietcombank)`?**
  _High betweenness centrality (0.572) - this node is a cross-community bridge._
- **What connects `10-month Trade Turnover ~1,010.6 bn USD`, `Draft decree replacing ND 83/2014 on petroleum pricing`, `Slow NSTW disbursement for national target programs (8.73%)` to the rest of the system?**
  _125 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ocr_mbs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05158324821246169 - nodes in this community are weakly interconnected._
- **Why does `ingest-tcbs SKILL.md` connect `ingest-tcbs SKILL.md` to `ocr_mbs.py`, `Ngành Bất động sản nhà ở · Ngành Bất động sản nhà ở`, `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · 2026-12-10 (Thứ Năm)`?**
  _High betweenness centrality (0.374) - this node is a cross-community bridge._
- **Should `Ngành Bất động sản nhà ở · Ngành Bất động sản nhà ở` be split into smaller, more focused modules?**
  _Cohesion score 0.05307797537619699 - nodes in this community are weakly interconnected._
- **Why does `ingest-mbs SKILL.md` connect `Vĩ mô Việt Nam (tăng trưởng, lạm phát, tiền tệ, tỷ giá) · 2026-12-10 (Thứ Năm)` to `ocr_mbs.py`, `write_notes.py`, `ingest-tcbs SKILL.md`?**
  _High betweenness centrality (0.141) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `No prod deploys on Monday` and `Pefima data syncs every Monday`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._