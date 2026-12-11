## S48 – 2026-12-11 – GĐ 3B gói L0 (kiểm tra ngôn ngữ)

- Rà soát thư viện (token, truy xuất, ngôn ngữ) và ghi kế hoạch chuyển sang chỉ tiếng Anh vào GOAL_MAP mục 3B (gói L0–L8). Skill library-autopilot trỏ ưu tiên sang 3B.
- L0 xong: `tools/check_language.py` (báo cáo theo thư mục; `--strict PATH` thoát 1 nếu còn tiếng Việt hoặc không quét được file; `--list`; `--self-test`), gắn vào `ci.py --quick` ở chế độ báo cáo. Baseline `tracking/optimization/language_baseline.json`: quét 2426 file, 1466 file còn tiếng Việt (213.555 ký tự); nặng nhất `20_structured/instructions` 799 file / 91 k ký tự, `20_structured/error_codes` 124/124, `30_templates` G03 16 k. Allowlist: ablation, tessdata, history, archive, tracking, GOAL_MAP/CLAUDE.md.
- Kiểm: `check_language --self-test` PASS; `ci.py --quick` PASS=25 FAIL=0. Bridge Codex thử `print(1)` OK (gpt-6.2-sol/high) nhưng L0 không dùng luồng Codex (một script, không chia phạm vi được).
- Chưa commit. Tiếp theo: L1 (MCP tiếng Anh + gọn token, một file nên làm tuần tự, có thể giao Codex 1 luồng cho phần thông báo trong plc_lint/plc_validate/plc_convert). Dịch 5 luồng song song bắt đầu ở L2 (theo nhóm instructions, cần người duyệt approvals.csv).

## S48 (tiếp) – GĐ 3B gói L1 (MCP tiếng Anh + gọn token)

- `mcp_server.py`, `plc_templates.py`: thông báo/mô tả tool tiếng Anh; JSON nén; bảng `docs` một lần/phản hồi, bỏ `path`; tra theo query mặc định trả tóm tắt; `crossref_lookup`/`map_address`/`list_sources` gọn; `get_template` nhận `G01_star_delta`, `G01_basic/star_delta`, có ngưỡng điểm. Byte trước→sau: query timer 35298→2625, ADD 19572→3260, get_template query 23k→789, crossref 25025→8342, list_sources 7632→2761, map_address 5241→2219.
- 4 luồng Codex dịch phần còn lại của tools/ (lint/property/fixtures lint, st_parser/st_interp/code_eval/mutate, validate/convert/io, harness/check_library/validate_memory_map/measure_mcp). Luồng 1 và 2 treo sau khi sửa xong file (log đứng 10 phút), đã dừng tiến trình. Claude tự chạy lại: lần đầu 82 lỗi convert_ladder do luồng 1 dịch chuỗi emitter Siemens LAD trong `ladder_ir.py` (chuỗi này đã nằm trong export của 30_templates) → hoàn tác file đó bằng git checkout, dời sang L4.
- Kiểm: `evaluate_mcp_tools` 305/305, `ci.py --quick` 25/25, `plc_templates --self-test` PASS, eval_v1 literal 83%→84% (không tụt).
- Còn tiếng Việt trong tools/: pipeline (inventory_instructions, knowledge_issues, grade_ablation, benchmark_retrieval, extract, apply_review, run_ablation, classify, extract_report), từ đồng nghĩa trong plc_templates, ~41 fixture. Chưa commit. Tiếp theo: L2 (dịch 20_structured/instructions theo nhóm, qua apply_proposal + người duyệt).

## S48 (tiếp) – GĐ 3B gói L2 (dịch 20_structured/instructions)

- Đổi cách làm: thay vì dịch từng file, gom chuỗi tiếng Việt duy nhất (4643 chuỗi, 393 k ký tự; phần lớn lặp giữa các bản ghi) vào bảng; Codex dịch theo lát 120–150 chuỗi; `tools/l2_translate.py` (extract/slices/check/merge/build) kiểm: đủ id, không còn dấu tiếng Việt/ký tự , số và định danh giữ nguyên. Cầu nối chỉ cho 5 lượt trình duyệt cùng lúc nên 4 luồng thường lỗi; chạy 2 luồng ổn định hơn. Lượt đầu (4 luồng dịch cả chunk) dừng sớm ở ~23%.
- Dựng 7 đề xuất (một issue/nhóm, op `set` theo trường cấp 1, nguồn = sources[0] của bản ghi): KI-0063 mitsubishi_fx5 (287 file), KI-0064 plcopen part1 (45), KI-0065 plcopen part4 (2), KI-0066 siemens_pid (3), KI-0067 siemens_s7_1200 (102), KI-0068 veichi_vc (264), KI-0069 iec_61131_3_1996 (84). KI-0062 ghi sổ nhầm trùng ID với file đề xuất cũ khác (memory_maps) → WONTFIX, iec nộp lại thành KI-0069. Trạng thái PROPOSED.
- Claude kiểm: `apply_proposal validate` 7/7 VALID; áp thử lên bản sao tạm rồi `validate_knowledge` 7/7 PASS (không đổi 20_structured thật); `apply_proposal --self-test` 20/20 (đã thêm cache trang nguồn để đề xuất lớn chạy ~1 giây).
- Cần người duyệt: ghi `tracking/approvals.csv` cho KI-0063…KI-0069 (có thể mẫu 5–10 bản ghi trong `plan`), rồi `knowledge_issues.py set-status … APPROVED` và `apply_proposal.py apply KI-00xx`; sau đó `build_aliases.py`, `evaluate_mcp_tools`, eval_v1.
- Còn lại của L2: README nhóm (panasonic_fp0r) và nhiễu `aliases_en.json` (tab trang, alias bị cắt) — gộp vào L3. Omron/DL405 không có tiếng Việt. Chưa commit.
- S48 (L2 áp dụng): người dùng duyệt trong chat và cho phép Claude ghi approvals.csv; ghi 7 dòng KI-0063…0069 (approver tuanhoang224q). set-status APPROVED → `apply_proposal apply` 7/7 APPLIED → set-status APPLIED. validate_knowledge 7 nhóm PASS; build_aliases 1233/1373; `evaluate_mcp_tools` 305/305; ci quick đạt. eval_v1: literal 83%→75%, assisted 100%→96%: tụt do truy vấn tiếng Việt (60/84 câu); lang=en 100%, keyword 100%; 4 assisted fail (I04, I05, I12) đều dùng truy vấn Việt. Không sửa baseline; L5 tạo eval_v2_en. Hoàn tác: `apply_proposal.py revert <change_id>` (tracking/knowledge_changes.csv). Chưa commit. Tiếp theo: L3 (memory_maps, error_codes, crossref, schemas md + README nhóm + S08–S14 md + nhiễu aliases).

## S48 (tiếp) – GĐ 3B gói L3 (memory_maps, error_codes, crossref, schemas md)

- Mở rộng `tools/l2_translate.py --scope l3` (error_codes, memory_maps, crossref; crossref lấy nguồn từ bản ghi lệnh được tham chiếu). 870 chuỗi duy nhất dịch bằng Codex (2 luồng, lát 32–125; lát 125 chuỗi lỗi ghi file do lệnh Windows quá dài → chia nhỏ 32).
- 24 file markdown (schemas CONVERSION_RULES/LADDER_IR_SPEC/ANALOG_V1_NOTES/README, memory_maps S15–S31, instructions S08–S14, README nhóm, error_codes/veichi_vc/README) Codex sửa trực tiếp (3 luồng; lượt đầu dừng ở 5/24, chạy lại 2 luồng): `check_language` không còn .md tiếng Việt trong 20_structured; `validate_memory_map` 9/9; ci quick 25/25. Lưu ý: .md không đi qua apply_proposal (chỉ hỗ trợ JSON).
- Đề xuất JSON: KI-0070 error_codes/siemens_pid (57 file), KI-0071 error_codes/veichi_vc (65), KI-0072 memory_maps (7), KI-0073 crossref (283 op). PROPOSED; `apply_proposal validate` 4/4; áp thử bản sao tạm: validate_knowledge error_code PASS cả 2 nhóm (memory_maps/crossref được `apply` kiểm lại khi áp dụng, có rollback). Chưa ghi approvals (quyền ghi trước đó chỉ cho KI-0063…0069).
- Còn: duyệt KI-0070…0073, rồi apply + build_aliases + harness; nhiễu aliases_en.json. Chưa commit.
- S48 (L3 áp dụng): người dùng duyệt và cho phép ghi approvals; ghi 4 dòng KI-0070…0073, APPROVED → `apply_proposal apply` 4/4 → APPLIED. build_aliases 1233/1373, validate_memory_map 9/9, harness 305/305, ci quick 25/25. eval_v1 báo lỗi gold vì 10 tên vùng nhớ tiếng Việt (region.name) → đổi sang tên tiếng Anh theo bảng dịch trong 50_eval/eval_v1.json (chỉ 10 dòng); điểm giữ literal 75%/assisted 96% (như sau L2, tụt do 60 câu hỏi tiếng Việt, thay ở L5). Chưa commit. Tiếp theo: L4 (30_templates, kèm chuỗi emitter Siemens LAD trong ladder_ir.py và từ đồng nghĩa trong plc_templates.py).

## S48 – L4 (dở, tạm dừng theo yêu cầu người dùng)
- Chạy 5 luồng Codex cho `30_templates/`: 7/20 lát chuỗi ladder xong (`tracking/l4/out/`), 3 luồng markdown chưa sửa file nào (md1/md2 lỗi "turn token invalid", md3 chưa ghi kết quả).
- Đã dừng toàn bộ tiến trình Codex. `30_templates/` chưa thay đổi.
- Bản dịch emitter Siemens lưu ở `tracking/l4/ladder_ir_en.patch` (đã hoàn nguyên `tools/ladder_ir.py` để export trên đĩa khớp; áp lại + regenerate export sau khi apply proposal L4).
- `tools/plc_templates.py` đã English-only (self-test PASS).
- Kiểm tra: harness 305/305, ci --quick 25/25.
- Việc còn lại: L4 (check/merge các lát, dịch markdown/testcases, proposal + duyệt, regenerate export), rồi L5–L8.

## S48 (tiếp) – GĐ 3B gói L4 (dịch 30_templates) xong

- Markdown/testcases: `tools/l4_md.py` (extract/slices/check/apply) gom 3498 dòng/chuỗi duy nhất của 112 file (README, vendor_*.md, testcases.json), 59 lát × 60 chuỗi chạy 5 luồng Codex (lệnh ngắn, ghi từng đợt vào `tracking/l4m/out*`), chạy lại 134 chuỗi lỗi/thiếu; apply giữ kiểu xuống dòng. Cách dịch cả file cho từng luồng bị cắt vì giới hạn độ dài lệnh Windows → bỏ.
- Ladder: 1790 chuỗi (`l2_translate.py --scope l4`), KI-0074 (76 file, 223 op) người dùng duyệt trong chat, Claude ghi approvals, APPLIED. Áp `tracking/l4/ladder_ir_en.patch` (emitter Siemens), tái sinh export 82 mẫu bằng `ladder_ir.py export`.
- Sửa công cụ: `check_library.py` nhận nhãn trang `page/pages` (46 lỗi SOURCE_PAGE_MISSING do bản dịch); `evaluate_mcp_tools.py` thay 10 truy vấn tìm mẫu tiếng Việt bằng tiếng Anh.
- Kiểm: evaluate_templates 2264/76; harness 305/305; ci quick 25/25; mutate_templates đã chạy G01–G09 (G10 chạy nền). check_language 30_templates còn 1 file (`.build_s43.py`).
- Lưu ý tốc độ Codex: mỗi lát ~7 phút, ~360 k token do ngữ cảnh gửi lặp mỗi lượt; lát lớn hơn + `medium` + bỏ tự kiểm tra trong prompt sẽ nhanh hơn. Chưa commit. Tiếp theo: L5 (`40_rules`, `50_eval`, eval_v2_en).

## S48 (tiếp) – GĐ 3B gói L5 (40_rules, 50_eval) xong

- `l4_md.py --scope l5`: 849 chuỗi / 70 file (40_rules md + rules.json, eval_v0, eval_v2_en = bản sao eval_v1, 30 đề code task/reference/testcases, README, retrieval_en, mcp_bench), 29 lát × 30 chuỗi, 5 luồng Codex `medium` chạy một lượt (0 lỗi `check`). Ghi thẳng, không qua apply_proposal (40_rules/50_eval không thuộc 20_structured/30_templates).
- `eval_v1.json` → `50_eval/archive/eval_v1_vi.json`, `parts/B_items.json` → `archive/B_items_vi.json` (git mv). `evaluate_eval.py`: bỏ điều kiện ≥30% câu tiếng Việt, baseline/last theo hậu tố `_en`, không lỗi khi nhóm rỗng; `knowledge_issues.py` đọc eval_v2_en.
- Đo: eval_v2_en literal 95% / assisted 100% (baseline mới `tracking/eval_baseline_en.json`); eval_v0 literal 83%→93%; `evaluate_code_eval` 30/30; validate_rules 0 lỗi sau khi đồng bộ 21 tiêu đề md theo rules.json; ci quick đạt.
- Chưa commit (L4+L5 gộp). Tiếp theo: L6 (skill plc-programming + library-autopilot tiếng Anh gọn, tách GOAL_MAP, status.py --brief).
