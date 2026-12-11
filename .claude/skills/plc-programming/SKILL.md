---
name: plc-programming
description: Quy trình lập trình PLC dựa trên PLC_LIBRARY. Dùng khi người dùng hỏi về lệnh PLC, địa chỉ thiết bị, vùng nhớ, timer/counter, hoặc nhờ viết, sửa, giải thích chương trình PLC (ST, Ladder, IL) cho Mitsubishi FX, IEC 61131-3/CODESYS, PLCopen Motion hay hãng khác. Đầu ra luôn có ST và Ladder, kèm nguồn doc_id + trang.
---

# Lập trình PLC với PLC_LIBRARY

Trả lời bằng tiếng Việt. Tri thức lấy từ MCP server `plc-library`, không lấy từ trí nhớ. Mỗi dữ kiện kỹ thuật (chữ ký lệnh, dải địa chỉ, đơn vị timer, latch) phải có nguồn `doc_id` + trang PDF.

## 1. Xác định bối cảnh (hỏi nếu thiếu, tối đa 1 lượt)
- Hãng và dòng CPU cụ thể (FX5U, FX3U, FX1S, S7-1200…). Khác dòng thì khác lệnh và dải địa chỉ.
- Với yêu cầu viết code: danh sách I/O (địa chỉ, NO/NC, ý nghĩa), trình tự hoạt động, điều kiện an toàn (dừng khẩn, quá tải, interlock).
- Nếu người dùng không trả lời thì giả định hợp lý và **ghi rõ giả định** ở đầu câu trả lời.

## 2. Tra cứu
**Ngôn ngữ**: người dùng hỏi bằng tiếng Việt, nhưng mọi tham số tra cứu phải viết bằng **tiếng Anh**: mnemonic (ZCP, TON, MC_Power) hoặc thuật ngữ đúng như trong manual (zone compare, on-delay timer, holding registers). Không truyền nguyên câu tiếng Việt vào `search_manual`, vì chỉ mục toàn văn là tiếng Anh. Nếu lần đầu không ra kết quả, thử lại bằng từ đồng nghĩa tiếng Anh, bớt từ, hoặc mnemonic. Câu trả lời cho người dùng vẫn viết bằng tiếng Việt.

1. `list_sources`: xem dòng CPU đó đã có dữ liệu cấu trúc chưa.
2. `get_instruction`: lấy chữ ký, toán hạng, kiểu dữ liệu, ngữ nghĩa và ràng buộc. Nếu không biết mnemonic thì dùng `query`. Một mnemonic có thể có nhiều chữ ký, nên chọn theo `family` và `operands`.
3. `crossref_lookup`: tra lệnh tương đương theo `source_id` hoặc `mnemonic`, `source_vendor`/`source_family` tùy chọn và `target_vendor`/`target_family`. Kết quả có bản ghi lệnh hai phía, nguồn `doc_id` + trang và `note` về khác biệt. Chỉ dùng để đối chiếu chức năng, phải đọc ghi chú, toán hạng và ngữ nghĩa trước khi chuyển đổi. `include_related: true` để lấy thêm biến thể liên quan.
4. `map_address`: kiểm tra mọi địa chỉ dùng trong code (X/Y của FX là **hệ bát phân**: X10 nằm sau X7; timer khác bước thời gian theo dải; vùng latch). Siemens S7-1200 địa chỉ theo byte: I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1; `M100` kiểu Mitsubishi không tương đương `MB100`. S7-200 SMART: VB/VW/VD, AIW (byte chẵn), SM, T37/C10/HC0/AC0; truyền model vào family (vd SR30). Veichi VC: X/Y bát phân, family VC1S hoặc VC1; T0–209 100 ms, T210–251 10 ms, T252–255 1 ms.
5. `get_error_code`: tra mã lỗi đã chuẩn hóa (hiện có ErrorBits của PID_Compact/PID_3Step/PID_Temp). Mã tổ hợp được tách thành từng bit.
6. `search_manual`: dùng khi chưa có dữ liệu cấu trúc (Siemens, Omron, Panasonic, Veichi, Inovance, AutomationDirect…) hoặc khi cần chi tiết ngoài bản ghi. Dùng thuật ngữ tiếng Anh, ít từ (các từ nối AND).
6a. **Gọi tool qua dòng lệnh** (khi không có MCP): `python tools/mcp_server.py call <tool> @args.json` hoặc `... call <tool> -` (JSON qua stdin). Đừng truyền JSON nội dòng trong PowerShell (dấu nháy bị mất).
6b. **`search_manual` báo lỗi mở DB** (có trường `fallback`): tra `tracking/registry.csv` lấy doc_id rồi đọc `10_processed/text/<nhóm>/<doc_id>.md` (marker `<!-- page: N -->`); nói rõ đã dùng đường dự phòng. Máy có thể không có `rg`: dùng Select-String/Python.
6c0. `validate_code` với ST viết tay: `st_code` + `testcases` (+ `interface` tuỳ chọn: `{"inputs":["A"],"outputs":{"Y":"BOOL"}}` hoặc danh sách `[{name,type,role}]`). ST khai báo biến trong `VAR` thường vẫn được chấp nhận.
6c1. Trích nguồn đúng manual của **dòng CPU được hỏi** (FX5U ≠ FX3U ≠ FX2N): kiểm `family`/title của kết quả trước khi lấy doc_id.
6c. **Mọi câu trả lời tra cứu phải kết thúc bằng nguồn `doc_id` + trang**, kể cả khi dữ liệu đến từ bảng vùng nhớ/mẫu; lấy từ trường `sources` của kết quả tool. Địa chỉ không thuộc dòng đó (vd Q0.0 với FX3U, X18 vì bát phân) thì nói rõ vì sao không hợp lệ và nêu dạng đúng.
6. Không tìm thấy thì nói rõ "thư viện chưa có dữ liệu cho …", **không đoán** chữ ký lệnh hay dải địa chỉ.

## 3. Viết code
- **Tìm mẫu trước**: `get_template` với `query` (tiếng Việt hoặc Anh, vd "sao tam giác", "bơm luân phiên", "modbus timeout"). Có mẫu gần đúng thì lấy bằng `template_id` (mặc định trả README, ST, Ladder-IR, FX3U IL; `formats: "all"` lấy thêm PLCopen XML, Siemens LAD, testcases, vendor_notes) rồi chỉnh theo I/O của người dùng. Ghi rõ đã dựa trên mẫu nào.
- Không có mẫu: đọc `20_structured/schemas/LADDER_IR_SPEC.md`, `CONVERSION_RULES.md` (và `ANALOG_V1_NOTES.md` khi cần INT/DINT/REAL, so sánh, MOVE, số học) rồi viết Ladder-IR.
- Đầu ra gồm:
  1. **Bảng I/O và biến**: địa chỉ, kiểu, ý nghĩa.
  2. **ST** (IEC 61131-3; ghi rõ profile: CODESYS hoặc GX Works3).
  3. **Ladder**: Ladder-IR JSON khi nằm trong phạm vi profile (contact NO/NC, nối tiếp/song song, coil normal/set/reset, TON, CTU), cộng thêm IL hoặc mô tả rung cho hãng đích. Nếu nằm ngoài phạm vi Ladder-IR thì mô tả rung bằng văn bản và nói rõ là chưa xuất được.
- An toàn: dừng khẩn và quá tải phải là tiếp điểm thường đóng (NC) ở phần cứng, xử lý như logic fail-safe; có interlock cho chiều thuận/nghịch; không dùng một coil ở hai rung; nêu rõ trạng thái khi mất nguồn hoặc khởi động lạnh.

## 4. Kiểm tra trước khi trả lời
- Có Ladder-IR thì gọi `validate_code` (truyền `ladder_ir`, kèm `testcases` nếu viết được vài ca kiểm thử theo định dạng testcases.json). Sửa đến khi `ok: true`; lint mức warning (thiếu khoá chéo, DIV chưa chặn 0, SET thiếu RESET...) phải sửa hoặc giải thích. ST viết tay: truyền `st_code` (kèm `testcases`) – parser + ngữ nghĩa + mô phỏng tập con CODESYS Standard (GĐ 7.3). Trước khi trả code, đối chiếu `40_rules/CODE_OUTPUT_CHECKLIST.md` và `40_rules/SAFETY.md`.
- Sinh ST, IL Mitsubishi, PLCopen XML, mô tả Siemens bằng `convert_ladder` từ IR đã hợp lệ, không chép tay; nêu lại các `warnings` và `format_note` cho người dùng.
- Đối chiếu từng địa chỉ bằng `map_address` và từng lệnh bằng `get_instruction`.

## 5. Trình bày
- Mục cuối **Nguồn**: liệt kê `doc_id`, tên tài liệu, trang.
- Mục **Giới hạn**: dữ liệu ở mức `source_checked` (đã đối chiếu manual), code **chưa biên dịch trong IDE và chưa chạy trên PLC thật**; người dùng phải kiểm thử trước khi vận hành.
