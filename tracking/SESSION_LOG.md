# Nhật ký phiên

Nhật ký S00–S47 và S48 chi tiết: `tracking/history/` (SESSION_LOG_S*.md). File này chỉ giữ mục gần nhất.

## S48 – 2026-12-11 – GĐ 3B L0–L5 (chuyển sang chỉ tiếng Anh)
- L0: checker, 1466/2426 file Việt, 213.555 ký tự; CI 25/25.
- L1: MCP Anh, byte timer 35298→2625, ADD 19572→3260, template 23k→789, crossref 25025→8342, sources 7632→2761, map 5241→2219; harness 305/305, CI 25/25, eval 84%.
- L2: instructions 4643 chuỗi; KI-0063–0069 APPLIED; harness 305/305, CI đạt, eval 75/96%, en 100%.
- L3: 870 chuỗi, 24 md; KI-0070–0073 APPLIED; map 9/9, harness 305/305, CI 25/25, eval 75/96%.
- L4: templates 3498+1790 chuỗi; KI-0074 APPLIED, 82 export; eval 2264/76, harness 305/305, CI 25/25.
- L5: rules/eval 849 chuỗi/70 file; eval_v2_en 95/100%, v0 83→93%, code 30/30, rules 0 lỗi, CI đạt.
- Công cụ mới: tools/check_language.py, tools/l2_translate.py (--scope l2|l3|l4), tools/l4_md.py (--scope l4|l5); Codex dịch theo lát, check/merge, ghi từng đợt.
- Bẫy đã gặp: lệnh Windows cắt khi giao cả file; cầu nối ~5 phiên; nới checker khi đổi dấu thập phân/nhãn trang.
- Chưa commit.
- L6: skill Anh (4,2 + 4,4 KB), GOAL_MAP 42→3,4 KB, SESSION_LOG 110→1,3 KB (lưu tracking/history/), status --brief; map_address trả `rule`; CI 25/25, harness 305/305, eval_v2_en 95% không tụt. Chưa chạy ablation agent.
- L7: ci.py thêm `check_language --strict` (20_structured, 30_templates, 40_rules, 50_eval, .claude/skills, docs) → CI 26/26; .build_s43.py chuyển sang tracking/history/; docs/TOOLS.md dịch Anh; MCP trả `language_warning` khi query/mnemonic/template_id/group có tiếng Việt. Làm trực tiếp, không dùng Codex (việc nhỏ).
- L8: git rm --cached (file còn trên đĩa) chi_sim 44 MB, _eval82, _prompts_s45/s47, audit_s46, ablation/runs, tracking/l4 (≈450 file) + .gitignore thêm l4m/l5m/l6/_parallel; md1_translate.py, translate_slice_041.py → tracking/history/. Người dùng: "gọn nhất, sửa ở trên máy trước". Giữ jpn (4 tài liệu ja). CI 26/26.
- Tiếp theo: GĐ 5 còn lại / 7.2 (xem GOAL_MAP mục 3); chờ người dùng chốt commit.
Chi tiết S48: tracking/history/SESSION_LOG_S48_L0-L5.md

## S49 – 2026-12-11 – Rút gọn phản hồi MCP
- get_template -73%, search_manual ~-50%, get_instruction -25%, map_address/validate/convert -23..-52%, tools/list -16%; bench MCP 85,9→90,6%; CI 26/26, harness 305/305. 4 luồng Codex (2 xong, 2 treo) + Claude sửa tay get_instruction.
- Xóa 135 PDF Đức (00_raw) + text; registry giữ SKIP. Index không đổi (chưa từng được lập chỉ mục).
- Còn: 6 ca bench FAIL, file Omron NEW.
