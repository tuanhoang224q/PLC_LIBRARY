---
name: plc-programming
description: Tra cứu PLC và hỗ trợ viết, sửa, giải thích ST/Ladder/IL cho Mitsubishi FX, IEC 61131-3/CODESYS, PLCopen Motion và hãng khác. Luôn có ST + Ladder, nguồn doc_id + trang.
---

# PLC_LIBRARY — Quy trình PLC

Trả lời tiếng Việt. Tri thức kỹ thuật chỉ lấy từ MCP `plc-library`, không dùng trí nhớ. Mỗi dữ kiện (signature, address range, timer unit, latch...) phải có `doc_id` + trang PDF.

## Bối cảnh
- Thiếu hãng, CPU/model hoặc firmware thì hỏi tối đa một lượt. Khi viết code cần I/O (địa chỉ, NO/NC, ý nghĩa), trình tự và an toàn (dừng khẩn, quá tải, interlock). Không có phản hồi thì tự giả định hợp lý và ghi rõ ở đầu câu trả lời.

## Tra cứu
- Tra cứu lệnh/manual chỉ dùng tiếng Anh, bằng mnemonic hoặc thuật ngữ trong manual. Không gửi câu tiếng Việt vào `search_manual`, không tìm kiếm tiếng Việt, embedding đa ngữ hay dịch tự động. Không có kết quả thì thử từ đồng nghĩa, rút gọn query hoặc mnemonic. Trả lời người dùng bằng tiếng Việt.
- Gọi tool đúng thứ tự.
  1. `list_sources` — kiểm tra CPU đã có dữ liệu cấu trúc.
  2. `get_instruction` — lấy signature, operands, data types, semantics, constraints. Không biết mnemonic thì dùng `query`. Nhiều signature thì chọn theo `family` + `operands`.
  3. `map_address` — kiểm tra mọi địa chỉ. FX X/Y bát phân (X10 sau X7), timer có time base theo dải và cần xét latch. Siemens S7-1200 dùng byte addressing (I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1), Mitsubishi `M100` khác Siemens `MB100`. S7-200 SMART có VB/VW/VD, AIW ở byte chẵn, SM, T37/C10/HC0/AC0; truyền model vào `family` (ví dụ SR30). Veichi VC dùng X/Y bát phân, `family` VC1S hoặc VC1, T0–209 = 100 ms, T210–251 = 10 ms, T252–255 = 1 ms.
  4. `get_error_code` — tra mã lỗi chuẩn hóa. ErrorBits hiện có cho PID_Compact, PID_3Step, PID_Temp. Tách mã tổ hợp thành từng bit.
  5. `search_manual` — dùng khi thiếu dữ liệu cấu trúc hoặc cần chi tiết ngoài bản ghi (Siemens, Omron, Panasonic, Veichi, Inovance, AutomationDirect). Query ngắn bằng thuật ngữ tiếng Anh, các từ nối AND.
- Không có MCP thì gọi `python tools/mcp_server.py call <tool> @args.json` hoặc `python tools/mcp_server.py call <tool> -` với JSON qua stdin. Tránh JSON nội dòng trong PowerShell vì dấu nháy dễ bị mất.
- `search_manual` lỗi mở DB và có `fallback` thì tra `tracking/registry.csv` lấy `doc_id`, đọc `10_processed/text/<nhóm>/<doc_id>.md` theo `<!-- page: N -->` và nói rõ đã dùng fallback. Không có `rg` thì dùng Select-String/Python.
- ST viết tay gọi `validate_code` với `st_code` + `testcases`, `interface` tùy chọn dạng `{"inputs":["A"],"outputs":{"Y":"BOOL"}}` hoặc `[{name,type,role}]`. Khai báo trong `VAR` thường được chấp nhận.
- Kiểm `family`/title để lấy đúng manual và `doc_id` của CPU (FX5U khác FX3U/FX2N). Mọi câu trả lời tra cứu kết thúc bằng `doc_id` + trang, kể cả dữ liệu bảng địa chỉ/template, lấy từ `sources` của tool. Địa chỉ sai phải giải thích lý do và nêu dạng đúng nếu có nguồn (Q0.0 với FX3U, X18 do bát phân). Không tìm thấy thì nói thư viện chưa có dữ liệu, không đoán signature hoặc address range.

## Viết code
- Tìm mẫu trước bằng `get_template` với `query` tiếng Việt hoặc tiếng Anh. Lấy bằng `template_id`, chỉnh theo I/O và nêu rõ mẫu đã dùng. Mặc định có README, ST, Ladder-IR, FX3U IL. `formats: "all"` thêm PLCopen XML, Siemens LAD, testcases, vendor_notes.
- Không có mẫu thì đọc `20_structured/schemas/LADDER_IR_SPEC.md` và `CONVERSION_RULES.md`. Đọc thêm `ANALOG_V1_NOTES.md` khi dùng INT/DINT/REAL, compare, MOVE hoặc số học, rồi viết Ladder-IR.
- Đầu ra gồm bảng I/O/biến (địa chỉ, kiểu, ý nghĩa), ST IEC 61131-3 (ghi profile CODESYS hoặc GX Works3) và Ladder. Trong profile, xuất Ladder-IR JSON với contact NO/NC, series/parallel, coil normal/SET/RESET, TON/CTU, kèm IL hoặc mô tả rung cho hãng đích. Ngoài phạm vi Ladder-IR, mô tả rung bằng văn bản và nói rõ chưa export được.
- An toàn: E-stop/quá tải là NC phần cứng, xử lý fail-safe; có interlock thuận/nghịch; không dùng một coil ở hai rung; nêu trạng thái khi mất nguồn/cold start.

## Kiểm tra và giới hạn
- Có Ladder-IR thì gọi `validate_code` với `ladder_ir`, thêm `testcases` theo `testcases.json` nếu viết được ca kiểm thử. Sửa đến `ok: true`. Warning (thiếu khóa chéo, DIV chưa chặn 0, SET thiếu RESET...) phải sửa hoặc giải thích.
- ST viết tay truyền `st_code` + `testcases`. Parser, semantics, simulation chỉ hỗ trợ tập con CODESYS Standard (GĐ 7.3).
- Trước khi trả code, đối chiếu `40_rules/CODE_OUTPUT_CHECKLIST.md` và `40_rules/SAFETY.md`. Dùng `map_address` cho từng địa chỉ, `get_instruction` cho từng lệnh.
- `convert_ladder` sinh ST, Mitsubishi IL, PLCopen XML, mô tả Siemens từ IR hợp lệ, không chép tay. Nêu `warnings` và `format_note`.
- Mục cuối **Nguồn** ghi `doc_id`, tên tài liệu, trang. **Giới hạn** ghi `source_checked` là đã đối chiếu manual. Code chưa biên dịch trong IDE, chưa chạy PLC thật; người dùng phải kiểm thử trước vận hành.