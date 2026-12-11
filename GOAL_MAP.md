# GOAL MAP – Thư viện AI lập trình PLC
Cập nhật: 2026-12-11 (S49)
Registry: 775 tài liệu; 514 INDEXED / 42.679 trang / 65.680 đoạn.

## Quyết định đã chốt

- Đầu ra ST + Ladder; dùng cho Claude, không làm giao diện.
- Không tải bù file lỗi.
- Bỏ 05_DELTA/06_ROCKWELL/22_VIETNAM và Inovance 5.6.
- 3B: tri thức, mẫu, tool, eval và chỉ dẫn chỉ dùng tiếng Anh; chat tiếng Việt.
- Tri thức chỉ sửa qua apply_proposal và người duyệt (approvals.csv).
- Không GraphRAG/Agentic RAG.

## 1. Quy tắc làm việc nhiều phiên

- Đầu phiên đọc GOAL_MAP.md, chạy `python tools/status.py --brief`.
- Mỗi phiên chỉ làm một gói trong hàng đợi.
- Mọi tài liệu phải có trong registry; chỉ xử lý phần chưa xong.
- Không sửa/xóa file gốc trong 00_raw/.
- Cuối phiên cập nhật registry, SESSION_LOG.md và tick mục 5.

## 2. Vòng đời trạng thái

NEW → EXTRACTED → CLASSIFIED → INDEXED → STRUCTURED → VERIFIED; nhánh DUP/OLD_REV/SKIP/ERROR.

Chống trùng: SHA-256; doc_code + revision (giữ bản mới); simhash 3 trang đầu (người xác nhận).

## 3. Hàng đợi

**Nguồn duy nhất của việc cần làm**, theo thứ tự:

- GĐ 5 còn lại:
  - 5.4 tùy chọn: Siemens PID cơ bản, hàm 11.5–11.12, Motion S7-1500.
  - 5.7 Omron CP1E: phần còn lại (carry/BCD, nhân chia, số thực).
  - 5.8 Panasonic FP0R: chương 13.
  - 5.10 truyền thông; 5.11 tổng hợp, rà bảng đối chiếu hãng.
  - Sau mỗi gói GĐ 5, chạy build_aliases.py.
- 7.2: đề code khó hơn; ablation chỉ dẫn.
- Sửa 6 ca FAIL của 50_eval/mcp_bench.json (hash mẫu cũ); nạp file Omron NEW (490 trang).
- Chờ người dùng chốt: có chuyển tài liệu quản lý sang tiếng Anh không? (135 tài liệu Đức: ĐÃ XÓA S49, giữ hàng registry SKIP.)

## 4. Giai đoạn

| GĐ | Nội dung | Trạng thái | Phiên hoàn thành/đã làm |
|---|---|---|---|
| 0 | Nền móng | ✅ | S00 |
| 1 | Trích xuất | ✅ | S01–S02 |
| 2 | Phân loại | ✅ | S03–S04 |
| 3 | Chỉ mục; 3.1 alias Anh | ✅ | S05, S19 |
| 4 | Schema, Ladder-IR | ✅ | S06 |
| 5 | Tri thức có cấu trúc | 🟡 | S07–S16, S20–S32 |
| 6 | Mẫu 6.1–6.10 | ✅ | S33–S41, S43–S44 |
| 7 | Eval, quy tắc, kiểm thử | 🟡 | S18, S45–S46 |
| 8 | Skill/MCP 8.0–8.2 | ✅ | S17, S42, S45b |
| 9 | Bảo trì theo nhu cầu | ⬜ | — |
| 3B L0 | Kiểm tra ngôn ngữ | ✅ | S48 |
| 3B L1 | Tool/MCP Anh, giảm token | ✅ | S48 |
| 3B L2 | Dịch bảng lệnh | ✅ | S48 |
| 3B L3 | Dịch vùng nhớ, lỗi, đối chiếu, schema | ✅ | S48 |
| 3B L4 | Dịch mẫu | ✅ | S48 |
| 3B L5 | Quy tắc, eval tiếng Anh | ✅ | S48 |
| 3B L6 | Chỉ dẫn, đầu phiên | ✅ | S48 |
| 3B L7 | Chặn CI | ✅ | S48 |
| 3B L8 | Vệ sinh repo | ✅ | S48 |

## 5. Tiến độ

Tick trực tiếp bảng mục 4 khi hoàn thành gói; hàng đợi chỉ cập nhật tại mục 3.

Chi tiết lịch sử, quy tắc dịch 3B, bảng L0–L8 đầy đủ, ghi chú GĐ 5.x: tracking/history/GOAL_MAP_HISTORY.md
