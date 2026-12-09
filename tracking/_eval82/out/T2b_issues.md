# T2b - Nhật ký tra cứu

- Khởi tạo, list_sources thành công; đã đọc Skill, checklist, SAFETY. rg không cài đặt, dùng Select-String/Python. JSON qua stdin hoạt động. Output dài từ get_template và map_address bị cắt, truy vấn lại với bộ lọc trường.
- K01: get_template motor_start_stop, map_address X0/X1/Y0/M0 FX3U, validate_code, convert_ladder. Template tự giữ theo mức chưa đảm bảo Start giữ khi phục hồi, bổ sung M0 chống tự chạy. IR lần đầu thiếu comment/sources/assumptions, sửa và validate ok=true; lint 0 warning, 1 info ẩn. Testcase bổ sung đạt 12 scan: cold start giữ Start, tự giữ, Stop ưu tiên, phục hồi không tự chạy.
- K04: get_instruction CTU IEC, get_template product_counter, validate_code, convert_ladder. IR lần đầu thiếu comment/bindings/sources/assumptions, sửa ok=true. Emitter CODESYS dùng RESET, WORD trong khi IEC 1996 dùng R, INT; trình bày rõ 2 profile. Testcase bổ sung đạt 33 scan: 10 cạnh, giữ cảm biến và reset ưu tiên.
- K07: get_template axis_move_absolute_handshake, get_instruction MC_Power/MC_MoveAbsolute có dữ liệu. Template adapter trừu tượng, IR không biểu diễn FB motion thật; không validate được FB motion. Tốc độ/giới hạn cần cấu hình thực tế.
- B03: get_instruction MC_Halt có kết quả.
- B06: get_instruction FMOV FX5 có kết quả.
- B09: get_instruction NORM_X S7-1200 có kết quả.
- B12: get_instruction DRVA VC trả kết quả; manual có mâu thuẫn câu mô tả và toán hạng S1, đã ghi rõ.
- B15: get_instruction KP FP0R và query set reset; mnemonic đúng, truy vấn từ khóa trả SET/RST trước KP.
- B18: map_address T246 FX1N có kết quả, nhiều nguồn cho toàn bảng nhớ.
- B21: map_address M1024 FX3U có kết quả; nguồn trả cả các trang FX5 không liên quan, đã lọc.
- B24: map_address DT100 FP0R C32 có kết quả.
- B27: map_address AIW4 SR30 có kết quả, xác định SR/ST trong mô tả.
- B30: get_instruction RST FX5, RST VC, RSET CP1E; đầy đủ khác biệt timer/counter.
- B33: get_instruction LDF FX5/VC, LD NOT CP1E (tiếp điểm đảo mức, không phải cạnh xuống), truy vấn lại %LD cho CP1E có kết quả.
- B36: get_instruction XOR IEC và S7-1200, Siemens trả hai bản ghi (bit logic/word logic), chọn bản Boolean cho câu hỏi.
- B39: get_instruction MC_ReadActualPosition có dữ liệu nhưng không ghi số mục. search_manual lỗi "unable to open database file" khi mở 60_index/library.db. Dùng đường dự phòng tracking/registry.csv và 10_processed/text/17_PLCOPEN/adac5d8d5f77.md, xác nhận mục 3.24 ở PDF trang 3 và 73.
- Kiểm tra cuối phát hiện một số nội dung T2b thay đổi ngoài lần ghi vừa thực hiện và ký tự tiếng Việt bị hỏng. Đã khôi phục các câu theo kết quả tra cứu/kiểm thử của lượt này, viết lại nhật ký UTF-8 không BOM và kiểm tra lại.
