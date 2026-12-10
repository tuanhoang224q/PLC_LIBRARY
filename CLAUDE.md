# PLC_LIBRARY – Thư viện tri thức cho AI lập trình PLC

Giao tiếp với người dùng bằng **tiếng Việt**.

## Bắt đầu mỗi phiên (bắt buộc)
1. Đọc `GOAL_MAP.md` (lộ trình, hạn mức mỗi phiên, quy tắc chống trùng).
2. Đọc mục cuối của `tracking/SESSION_LOG.md`.
3. Chạy `python tools/status.py` – nếu có cảnh báo `!!` thì chạy `python tools/ingest.py --session Sxx` trước.
4. Chỉ làm **1 gói việc** của giai đoạn hiện tại, theo hạn mức trong GOAL_MAP.

## Kết thúc mỗi phiên (bắt buộc)
1. Cập nhật trạng thái trong `tracking/registry.csv` qua script, không sửa tay hàng loạt.
2. Cập nhật `tracking/instructions_done.csv`, `tracking/templates_done.csv` nếu có.
3. Thêm 1 mục vào `tracking/SESSION_LOG.md`.
4. Tick tiến độ mục 5 của `GOAL_MAP.md`.

## Cấu trúc
| Thư mục | Nội dung |
|---|---|
| `00_raw/` | Tài liệu gốc – **không sửa, không xóa** (project giải nén ở `00_raw/21_PROJECTS/`; tra `packages.csv.extracted_to`) |
| `00_inbox/` | Thả file mới vào đây rồi chạy `ingest.py` |
| `10_processed/` | Văn bản trích xuất (`text/<group>/<doc_id>.md`, trang `<!-- page: N -->`) |
| `20_structured/` | JSON lệnh, vùng nhớ, mã lỗi, schema |
| `30_templates/` | Mẫu ST + Ladder-IR (G01–G10) |
| `40_rules/`, `50_eval/` | Quy tắc an toàn/coding, bộ đề |
| `60_index/` | Chỉ mục tìm kiếm (không ở Git) |
| `tools/`, `tracking/` | Script; registry, checklist, nhật ký |

## Quy tắc dữ liệu
- Khóa tài liệu `doc_id` = 12 ký tự đầu sha256; bản trùng `<doc_id>~N`, `status=DUP`.
- Trạng thái: `NEW → EXTRACTED → CLASSIFIED → INDEXED → STRUCTURED → VERIFIED`; nhánh: `DUP`, `OLD_REV`, `SKIP`, `ERROR`.
- Script chỉ xử lý file ở trạng thái liền trước → không làm lại việc đã xong.
- Mọi tri thức trích xuất ghi nguồn: `doc_id` + số trang PDF (1-based).
- Đường dẫn trong registry tương đối, dùng `/`.
- Đầu ra code PLC luôn gồm **ST** và **Ladder** (đọc `20_structured/schemas/LADDER_IR_SPEC.md`).
- Tri thức chỉ sửa qua `tools/apply_proposal.py` khi `tracking/approvals.csv` có duyệt của NGƯỜI; AI không ghi approvals.
- Mức kiểm chứng hiện tại: `source_checked` / `software_checked`, chưa có `target_tested`.

## Git
Không commit `60_index/library.db`, `10_processed/chunks/`, `__pycache__/`, `*.log`, `tracking/logs/`, `.claude/settings.local.json`. File >100 MB bị GitHub chặn. Sau clone: `python tools/index_library.py --session Sxx --rebuild`.

## Tra cứu khi cần (không đọc trước)
- Công cụ pipeline và lệnh: `docs/TOOLS.md`
- Ghi chú theo gói/giai đoạn (GĐ 3 → 7.4, lệnh kiểm tra từng nhóm, bẫy đã gặp): `tracking/optimization/CLAUDE_archive/PHASE_NOTES.md`
- Tri thức PLC: dùng MCP `plc-library` và skill `plc-programming`; tự động chạy dự án: skill `library-autopilot`.
