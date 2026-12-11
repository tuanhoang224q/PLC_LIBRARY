---
name: library-autopilot
description: Tự chạy các gói việc còn lại của dự án PLC_LIBRARY (GĐ 5 còn lại, 7.2, ablation/cắt tỉa chỉ dẫn, bảo trì) theo vòng lặp có kiểm soát. Dùng khi người dùng nói "chạy tiếp dự án", "làm gói tiếp theo", "autopilot", hoặc bắt đầu phiên Sxx mới.
---

# Autopilot PLC_LIBRARY

Giao tiếp tiếng Việt. Mỗi vòng = **1 gói việc**, rồi dừng và báo cáo. Chỉ lặp sang gói kế khi người dùng nói "tiếp tục".

## Vòng lặp

1. **Chọn gói**: chạy `python tools/status.py`, đọc mục cuối `tracking/SESSION_LOG.md`, rồi chọn gói đầu tiên trong "Hàng đợi" bên dưới còn chưa xong. Cảnh báo `!!` trong status → `python tools/ingest.py --session Sxx` trước.
2. **Lập phạm vi**: ghi doc_id + dải trang (PDF 1-based, marker `<!-- page: N -->` trong `10_processed/text/<nhóm>/<doc_id>.md`) và file được phép sửa. Đọc README nhóm đích và `tracking/instructions_done.csv` để không trích trùng.
3. **Trích xuất**: giao Codex theo "Chạy Codex" bên dưới (tối đa 4 luồng (người dùng chốt 2026-12-11), phạm vi không chồng nhau). Claude không tự trích hàng loạt.
4. **Kiểm tra bằng máy (bắt buộc, Claude tự chạy lại, không tin báo cáo của Codex)**: `python tools/ci.py --quick`; thêm `python tools/validate_knowledge.py --group <nhóm>` (hoặc `validate_memory_map.py`, `evaluate_templates.py`, `mutate_templates.py`) theo loại dữ liệu; đối chiếu ≥10% bản ghi với trang PDF.
5. **Gộp**: `python tools/build_aliases.py` → `python tools/evaluate_eval.py --eval 50_eval/eval_v1.json` (không được tụt so với `tracking/eval_baseline.json`) → ghi `instructions_done.csv` / `templates_done.csv` qua script.
6. **Đóng phiên**: thêm mục vào `tracking/SESSION_LOG.md`, tick `GOAL_MAP.md` mục 5. Chỉ commit khi người dùng yêu cầu.

## Hàng đợi (theo thứ tự)

0. **ƯU TIÊN (chốt 2026-12-11)**: `GOAL_MAP.md` mục 3B – chuyển thư viện sang chỉ tiếng Anh + giảm token, làm lần lượt gói L0 → L8 (gói đầu tiên còn ⬜). Theo đúng "Nguyên tắc dịch" trong mục đó; tri thức đã duyệt đi qua `apply_proposal.py` + người duyệt.
1. Hoàn tất ablation: `50_eval/ablation/` (đọc PREREGISTRATION.md; chạy lượt thiếu, kiểm response không phải lỗi bridge, `python tools/grade_ablation.py --key`), áp dụng luật cắt đã đăng ký, xoá chỉ dẫn thất bại, biến lỗi lặp lại thành lint/test.
2. 5.7 Omron CP1E: SUB có carry/BCD, MUL, DIV (tr.206–220), số thực tr.265+. Manual Software User's Manual đang NEW → extract → classify → index rồi làm bảng vùng nhớ CP1E.
3. 5.8 Panasonic FP0R: chương 13 Data Comparison từ tr.319.
4. 5.4 gói tùy chọn Siemens: PID cơ bản (CONT_C/CONT_S), hàm 11.5–11.12, Motion S7-1500.
5. 5.10 Truyền thông (Modbus, CC-Link, Profinet, EtherCAT), 5.11 gộp bảng đối chiếu hãng.
6. 7.2 đề code khó hơn (ngoài biến thể mẫu); xử lý issue OPEN trong `tracking/knowledge_issues.csv`.

**Bỏ qua (người dùng chốt)**: 5.6 Inovance. DL405 lệnh cơ bản chờ manual khác, không làm khi chưa có file.

## Chạy Codex

- Gọi `codex.exe` của extension VS Code (`~\.vscode\extensions\openai.chatgpt-*\bin\windows-x86_64\codex.exe`) qua bridge của người dùng (cổng 17841): `exec -C <repo> -s workspace-write -m chatgpt-web/gpt-6.2-sol -c model_reasoning_effort=high -o <out> -`, prompt qua stdin. Không đổi base_url, không gỡ bridge.
- **Thử trước**: chạy một lệnh `python -c print(1)` qua Codex. Nếu trả 404/429/"turn token invalid" → dừng, báo người dùng, không chạy hàng loạt.
- Tối đa 4 luồng, khởi chạy đồng thời. Mỗi luồng một thư mục/file riêng; phần dùng chung ghi vào `tracking/_parallel/` để Claude gộp rồi xoá tạm.
- Prompt mở bằng "HÃY THỰC HIỆN NGAY bằng công cụ". Ghi doc_id + trang, schema, file được phép sửa. Yêu cầu ghi kết quả dần.
- Sau mỗi đợt: grep ký tự hỏng `[0-9A-Za-z]\?[0-9A-Za-z]` trong `20_structured` rồi sửa; kiểm `response.md` không phải thông báo lỗi bridge (file nhỏ, chứa "HTTP 4xx"/"token").
- Thí nghiệm có chấm điểm: không tin số Codex tự báo; đo lại bằng script.

## Cổng người duyệt (KHÔNG tự làm)

- Ghi `tracking/approvals.csv` (chỉ người). Sửa tri thức đã duyệt đi qua `apply_proposal.py validate|plan|apply`.
- Nâng mức `target_tested` (cần bằng chứng IDE/PLC thật).
- Xoá hàng loạt file, commit/push, thay đổi cấu hình bridge Codex.
- Không sửa `00_raw/`. Không đoán dữ liệu thiếu: ghi "chưa có nguồn".

## Dừng và báo cáo

Khi xong một gói, hoặc bị chặn (bridge lỗi, thiếu nguồn, validator đỏ không sửa được), dừng và báo: đã làm gì, lệnh kiểm nào PASS/FAIL (kèm số), việc cần người duyệt, gói kế tiếp. Không báo "xong" khi chưa tự chạy lại kiểm tra.
