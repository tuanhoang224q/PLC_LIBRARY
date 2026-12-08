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
3. `map_address`: kiểm tra mọi địa chỉ dùng trong code (X/Y của FX là **hệ bát phân**: X10 nằm sau X7; timer khác bước thời gian theo dải; vùng latch). Siemens S7-1200 địa chỉ theo byte: I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1; `M100` kiểu Mitsubishi không tương đương `MB100`. S7-200 SMART: VB/VW/VD, AIW (byte chẵn), SM, T37/C10/HC0/AC0; truyền model vào family (vd SR30). Veichi VC: X/Y bát phân, family VC1S hoặc VC1; T0–209 100 ms, T210–251 10 ms, T252–255 1 ms.
4. `get_error_code`: tra mã lỗi đã chuẩn hóa (hiện có ErrorBits của PID_Compact/PID_3Step/PID_Temp). Mã tổ hợp được tách thành từng bit.
5. `search_manual`: dùng khi chưa có dữ liệu cấu trúc (Siemens, Omron, Panasonic, Veichi, Inovance, AutomationDirect…) hoặc khi cần chi tiết ngoài bản ghi. Dùng thuật ngữ tiếng Anh, ít từ (các từ nối AND).
6. Không tìm thấy thì nói rõ "thư viện chưa có dữ liệu cho …", **không đoán** chữ ký lệnh hay dải địa chỉ.

## 3. Viết code
- Đọc mẫu tham chiếu khi cần: `30_templates/00_conformance/` (start_stop, on_delay, count_three) và `20_structured/schemas/LADDER_IR_SPEC.md`, `CONVERSION_RULES.md`.
- Đầu ra gồm:
  1. **Bảng I/O và biến**: địa chỉ, kiểu, ý nghĩa.
  2. **ST** (IEC 61131-3; ghi rõ profile: CODESYS hoặc GX Works3).
  3. **Ladder**: Ladder-IR JSON khi nằm trong phạm vi profile (contact NO/NC, nối tiếp/song song, coil normal/set/reset, TON, CTU), cộng thêm IL hoặc mô tả rung cho hãng đích. Nếu nằm ngoài phạm vi Ladder-IR thì mô tả rung bằng văn bản và nói rõ là chưa xuất được.
- An toàn: dừng khẩn và quá tải phải là tiếp điểm thường đóng (NC) ở phần cứng, xử lý như logic fail-safe; có interlock cho chiều thuận/nghịch; không dùng một coil ở hai rung; nêu rõ trạng thái khi mất nguồn hoặc khởi động lạnh.

## 4. Kiểm tra trước khi trả lời
- Có Ladder-IR thì ghi ra file tạm và chạy `python tools/ladder_ir.py validate <file>`. Sửa đến khi đạt, hoặc báo lỗi còn lại.
- Đối chiếu từng địa chỉ bằng `map_address` và từng lệnh bằng `get_instruction`.

## 5. Trình bày
- Mục cuối **Nguồn**: liệt kê `doc_id`, tên tài liệu, trang.
- Mục **Giới hạn**: dữ liệu ở mức `source_checked` (đã đối chiếu manual), code **chưa biên dịch trong IDE và chưa chạy trên PLC thật**; người dùng phải kiểm thử trước khi vận hành.
