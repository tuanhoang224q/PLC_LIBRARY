# T1b issues

- Initial: list_sources OK; read SKILL, CODE_OUTPUT_CHECKLIST, SAFETY; 10 lookup questions, no code fields.
- B11: get_instruction PID_Compact/S7-1200 OK, có Mode/ModeActivate và trang cụ thể.
- B14: get_instruction KEEP/CP1E OK; bảng TR có mâu thuẫn được tool cảnh báo nhưng không ảnh hưởng câu hỏi.
- B17: map_address M400/FX1N OK; gọi lại do đầu ra lô dài bị cắt. Có điều kiện EEPROM 5 phút.
- B20: map_address T192/FX2N OK; nguồn map gồm nhiều trang tổng quan.
- B23: map_address A500.00/CP1H OK; tool phân biệt phạm vi toán hạng đích với quyền ghi từng bit.
- B26: map_address Q2.3/S7-1200 OK; parser trả byte, bit và physical=false.
- Môi trường: rg không có (CommandNotFoundException); dùng Select-String để xác nhận chữ ký CLI. JSON stdin theo Skill hoạt động. Không cần search_manual cho 6 câu trên.
- B29: get_instruction RS/IEC, RS/S7-1200, SR/S7-1200, KP/FP0R và KEEP/CP1E (tái sử dụng kết quả B14) đều OK. Siemens RS có nghĩa ngược IEC RS; phải tra SR riêng. Bản ghi KP cảnh báo câu mô tả nối tiếp/song song bất thường, không ảnh hưởng ưu tiên reset.
- B32: get_instruction CTU/FX5, CTU/veichi, CTU/S7-1200 OK; hành vi khác nhau theo hãng, không dùng một ngữ nghĩa chung.
- B35: get_instruction SET_BF/S7-1200, SETA/CP1E OK; kiểu toán hạng và ví dụ có sẵn.
- B38: get_instruction BCDTOR/DL405 OK; có kết quả K1234/K1, trang mục lục và trang mô tả.
- Không có trường code trong 10 câu nên không cần get_template, validate_code, convert_ladder; không cần get_error_code hay search_manual vì dữ liệu cấu trúc đủ. Không dùng fallback DB. Mức kiểm chứng source_checked, chưa chạy PLC/IDE. Ghi theo hai lô 6 + 4 câu.
