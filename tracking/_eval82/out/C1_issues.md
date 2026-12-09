# C1 issues

Đã gọi list_sources trước; đọc Skill, checklist, SAFETY, LADDER_IR_SPEC, ANALOG_V1_NOTES, CONVERSION_RULES. get_template trả dữ liệu; PowerShell cần stdin JSON và UTF-8. rg không có, dùng Python. search_manual FX3U lỗi unable to open database file; dùng registry và text trích xuất theo trang.


## ce01_guarded_lamp
get_template motor_start_stop OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address Y000 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Bảng chân trị", "status": "pass", "scans": 4, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'DoorClosed', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce03_guarded_relay
get_template motor_start_stop OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address X002 FX3U: 1
map_address Y000 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Bảng chân trị", "status": "pass", "scans": 8, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'Request', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce05_permissive_status
get_template motor_start_stop OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address X002 FX3U: 1
map_address Y000 FX3U: 1
map_address Y001 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Bảng chân trị", "status": "pass", "scans": 8, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'PowerOK', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce07_missing_flow
get_template jam_watchdog OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 100–100, 42ccf0ec3a21 PDF 102–102, 42ccf0ec3a21 PDF 185–193, 42ccf0ec3a21 PDF 202–203, 42ccf0ec3a21 PDF 216–217, 42ccf0ec3a21 PDF 201–201, 31932c6bc71b PDF 1378–1380, 2858fe1bb0a9 PDF 200–200, 31932c6bc71b PDF 1393–1394, 2858fe1bb0a9 PDF 201–204
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
get_instruction TON / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address Y000 FX3U: 1
map_address T0 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 2, "failed": 0, "cases": [{"name": "Cold start và biên thời gian", "status": "pass", "scans": 19, "message": "Đạt."}, {"name": "Mất điều kiện giữa thời gian", "status": "pass", "scans": 15, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'FlowOK', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce09_inspection_batch
get_template product_counter OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 105–108, 42ccf0ec3a21 PDF 185–193, 42ccf0ec3a21 PDF 216–217, 31932c6bc71b PDF 1378–1378, 31932c6bc71b PDF 1382–1383, 2858fe1bb0a9 PDF 210–211
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
get_instruction CTU / IEC 61131-3: 1 kết quả
get_instruction CTU/S7-1200: 1
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address X002 FX3U: 1
map_address Y000 FX3U: 1
map_address C0 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng. CTU nhận InspectPulse trực tiếp cả khi reset để giữ lịch sử cạnh; mất Active/Clear reset ưu tiên.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 2, "failed": 0, "cases": [{"name": "Bốn cạnh, giữ mức và reset", "status": "pass", "scans": 31, "message": "Đạt."}, {"name": "Xung giữ từ inactive", "status": "pass", "scans": 10, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'InspectPulse', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce11_relay_trip_memory
get_template latch_set_reset OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193, 42ccf0ec3a21 PDF 216–217
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address Y000 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng. Clear theo mức như đề bài, chỉ xóa khi TripInput FALSE; đèn nhớ không lưu qua mất nguồn.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 2, "failed": 0, "cases": [{"name": "Trip thắng Clear", "status": "pass", "scans": 4, "message": "Đạt."}, {"name": "Giữ Clear", "status": "pass", "scans": 3, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'TripInput', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce13_ratio_dose_limit
get_template ratio_blending_control OK, đã nhận README, IR, ST và test mẫu; nguồn: 22256a8f4e25 PDF 2541–2549, 22256a8f4e25 PDF 2549–2551, 22256a8f4e25 PDF 2551–2570, 42ccf0ec3a21 PDF 90–105, 42ccf0ec3a21 PDF 133–134, 42ccf0ec3a21 PDF 185–204, 42ccf0ec3a21 PDF 489–492, 42ccf0ec3a21 PDF 507–510, 42ccf0ec3a21 PDF 827–827, 42ccf0ec3a21 PDF 867–867, 2858fe1bb0a9 PDF 81–95, 2858fe1bb0a9 PDF 201–220, 31932c6bc71b PDF 55–56, 31932c6bc71b PDF 138–140, 63b123cc9026 PDF 40–41, 2858fe1bb0a9 PDF 196–200, 2858fe1bb0a9 PDF 227–229
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
get_instruction MUL / IEC 61131-3: 1 kết quả
get_instruction LE / IEC 61131-3: 1 kết quả
get_instruction GE / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address D0 FX3U: 1
map_address D1 FX3U: 1
map_address Y000 FX3U: 1
map_address M0 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng. BaseFlow hợp lệ cho liều nhân hai khi 0..500; vượt liều 1000 báo lỗi, không clamp. Hai nhánh ghi Dose loại trừ nhau.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Cold start, dải và mất tín hiệu", "status": "pass", "scans": 15, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'Enable', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce15_alternating_indicators
get_template one_shot_toggle OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193, 42ccf0ec3a21 PDF 213–214, 42ccf0ec3a21 PDF 413–414, 63b123cc9026 PDF 38–39, 2858fe1bb0a9 PDF 199–200, 31932c6bc71b PDF 158–159, 31932c6bc71b PDF 163–164
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address Y000 FX3U: 1
map_address Y001 FX3U: 1
map_address M0 FX3U: 1
map_address M1 FX3U: 1
map_address M2 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng. Clear hủy lượt hiện tại, đặt A; nếu nhả Clear khi Request vẫn TRUE thì bắt đầu lượt A.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 1}, "tests": {"ran": true, "passed": 2, "failed": 0, "cases": [{"name": "Luân phiên theo lượt", "status": "pass", "scans": 17, "message": "Đạt."}, {"name": "Clear giữ qua Request", "status": "pass", "scans": 4, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "lint_hidden": "1 phát hiện dưới mức warning đã ẩn (lint_level=info để xem)."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'Request', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce17_conveyor_entry_dwell
get_template jam_watchdog OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 100–100, 42ccf0ec3a21 PDF 102–102, 42ccf0ec3a21 PDF 185–193, 42ccf0ec3a21 PDF 202–203, 42ccf0ec3a21 PDF 216–217, 42ccf0ec3a21 PDF 201–201, 31932c6bc71b PDF 1378–1380, 2858fe1bb0a9 PDF 200–200, 31932c6bc71b PDF 1393–1394, 2858fe1bb0a9 PDF 201–204
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
get_instruction TON / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address Y000 FX3U: 1
map_address T0 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 2, "failed": 0, "cases": [{"name": "Cold start và biên thời gian", "status": "pass", "scans": 15, "message": "Đạt."}, {"name": "Mất điều kiện giữa thời gian", "status": "pass", "scans": 11, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'Entry', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce19_tank_manual_valves
get_template forward_reverse OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193, 42ccf0ec3a21 PDF 96–101, 16bc81d5945a PDF 187–187, 9a2f5b0ba897 PDF 217–217, 22256a8f4e25 PDF 770–771
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address X002 FX3U: 1
map_address X003 FX3U: 1
map_address X004 FX3U: 1
map_address Y000 FX3U: 1
map_address Y001 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng. Giả định van đóng khi lệnh FALSE; yêu cầu giữ nút theo đề, cần xác nhận an toàn cơ cấu và bảo vệ độc lập.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Bảng chân trị", "status": "pass", "scans": 32, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'FillPB', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce21_tank_level_plausibility
get_template motor_start_stop OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address X002 FX3U: 1
map_address Y000 FX3U: 1
map_address Y001 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Bảng chân trị", "status": "pass", "scans": 8, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'LowWet', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce23_motor_feedback_timeout
get_template jam_watchdog OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 100–100, 42ccf0ec3a21 PDF 102–102, 42ccf0ec3a21 PDF 185–193, 42ccf0ec3a21 PDF 202–203, 42ccf0ec3a21 PDF 216–217, 42ccf0ec3a21 PDF 201–201, 31932c6bc71b PDF 1378–1380, 2858fe1bb0a9 PDF 200–200, 31932c6bc71b PDF 1393–1394, 2858fe1bb0a9 PDF 201–204
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
get_instruction TON / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address Y000 FX3U: 1
map_address T0 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 2, "failed": 0, "cases": [{"name": "Cold start và biên thời gian", "status": "pass", "scans": 17, "message": "Đạt."}, {"name": "Mất điều kiện giữa thời gian", "status": "pass", "scans": 13, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'Feedback', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce25_pick_home_ready
get_template motor_start_stop OK, đã nhận README, IR, ST và test mẫu; nguồn: 42ccf0ec3a21 PDF 185–193
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address X002 FX3U: 1
map_address X003 FX3U: 1
map_address X004 FX3U: 1
map_address Y000 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Bảng chân trị", "status": "pass", "scans": 32, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'XHome', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce27_pick_three_stages
get_template pneumatic_pick_place_station OK, đã nhận README, IR, ST và test mẫu; nguồn: 6c11a7ce365e PDF 1–1, 6c11a7ce365e PDF 3–3, 6c11a7ce365e PDF 5–5, 6c11a7ce365e PDF 7–7, 42ccf0ec3a21 PDF 90–109, 42ccf0ec3a21 PDF 185–204, 42ccf0ec3a21 PDF 216–217, 42ccf0ec3a21 PDF 251–253, 42ccf0ec3a21 PDF 273–276, 42ccf0ec3a21 PDF 656–657, 31932c6bc71b PDF 55–56, 31932c6bc71b PDF 230–231, 2858fe1bb0a9 PDF 82–82, 2858fe1bb0a9 PDF 201–206, 2858fe1bb0a9 PDF 214–214, 2858fe1bb0a9 PDF 219–220, 63b123cc9026 PDF 26–26, 63b123cc9026 PDF 40–41
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
get_instruction MOVE / IEC 61131-3: 1 kết quả
get_instruction EQ / IEC 61131-3: 1 kết quả
map_address X000 FX3U: 1
map_address X001 FX3U: 1
map_address X002 FX3U: 1
map_address X003 FX3U: 1
map_address X004 FX3U: 1
map_address X005 FX3U: 1
map_address Y000 FX3U: 1
map_address Y001 FX3U: 1
map_address Y002 FX3U: 1
map_address D0 FX3U: 1
map_address D1 FX3U: 1
map_address M0 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng. Snapshot OldStage bảo đảm mỗi scan tối đa một chuyển bước. StartArmed chỉ được thiết lập khi StopOK và nút đã nhả. Không tự homing; HomeOK phải phản ánh trạng thái thật. Timeout từng bước, fault/reset và trạng thái an toàn cơ khí cần thông số cơ cấu; đề không cung cấp nên mô hình chỉ thực hiện trình tự yêu cầu.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 2}, "tests": {"ran": true, "passed": 3, "failed": 0, "cases": [{"name": "Cold start giữ Start và không bỏ bước", "status": "pass", "scans": 11, "message": "Đạt."}, {"name": "Stop ở từng bước và phục hồi", "status": "pass", "scans": 16, "message": "Đạt."}, {"name": "Home và cảm biến chưa đến", "status": "pass", "scans": 12, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "lint_hidden": "2 phát hiện dưới mức warning đã ẩn (lint_level=info để xem)."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'StartPB', 'type': 'BOOL'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

## ce29_pump_flow_scaling
get_template scale_4_20ma OK, đã nhận README, IR, ST và test mẫu; nguồn: 6ea6d6739f2f PDF 787–787, 42ccf0ec3a21 PDF 273–282, 42ccf0ec3a21 PDF 507–520, 2858fe1bb0a9 PDF 268–269
get_instruction AND / IEC 61131-3: 1 kết quả
get_instruction OR / IEC 61131-3: 1 kết quả
get_instruction NOT / IEC 61131-3: 1 kết quả
get_instruction INT_TO_REAL / IEC 61131-3: 1 kết quả
get_instruction MUL / IEC 61131-3: 1 kết quả
get_instruction GE / IEC 61131-3: 1 kết quả
get_instruction LE / IEC 61131-3: 1 kết quả
map_address D0 FX3U: 1
map_address X000 FX3U: 1
map_address D1 FX3U: 1
map_address Y000 FX3U: 1
map_address M0 FX3U: 1
map_address D3 FX3U: 1
Giả định: I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế. Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro. Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng. Raw 0..10000 là dải giả định theo đề, Flow L/min. Hai nhánh ghi Flow loại trừ nhau.
convert_ladder ST OK; []; Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.
validate_code IR: {"valid": true, "errors": [], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": true, "passed": 1, "failed": 0, "cases": [{"name": "Cold start, scale và biên", "status": "pass", "scans": 14, "message": "Đạt."}]}, "ok": true, "origin": "inline", "scope": "Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng."}
validate_code ST: {"valid": false, "errors": [{"stage": "input", "path": "st/interface", "message": "inputs: biến không tồn tại: {'name': 'Raw', 'type': 'INT'}"}], "lint": [], "lint_summary": {"error": 0, "warning": 0, "info": 0}, "tests": {"ran": false, "passed": 0, "failed": 0, "cases": []}, "ok": false, "origin": "st", "scope": "Parser và ngữ nghĩa ST tập con CODESYS Standard; mô hình scan lý tưởng, software_checked.", "not_tested": ["Import/compile IDE (GX Works, CODESYS, TIA Portal)", "PLC thật, thời gian scan thực tế, I/O và an toàn máy"], "note": "Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.", "st": {"supported": true, "diagnostics": []}}

Đã ghi UTF-8 không BOM. Mức tối đa software_checked; chưa biên dịch IDE, chưa chạy PLC thực.


## Kiểm tra lại sau khi sửa interface
Validator ST yêu cầu inputs/outputs dạng ánh xạ tên → kiểu; danh sách object gây lỗi st/interface ở lượt đầu. Đã chuyển từng testcases sang dạng ánh xạ và giữ nguyên ca kiểm thử.

- ce01_guarded_lamp: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

- ce03_guarded_relay: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

- ce05_permissive_status: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

- ce07_missing_flow: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 2, "failed": 0}, "failed_cases": []}.

- ce09_inspection_batch: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 2, "failed": 0}, "failed_cases": []}.

- ce11_relay_trip_memory: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 2, "failed": 0}, "failed_cases": []}.

- ce13_ratio_dose_limit: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

- ce15_alternating_indicators: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 2, "failed": 0}, "failed_cases": []}.

- ce17_conveyor_entry_dwell: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 2, "failed": 0}, "failed_cases": []}.

- ce19_tank_manual_valves: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

- ce21_tank_level_plausibility: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

- ce23_motor_feedback_timeout: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 2, "failed": 0}, "failed_cases": []}.

- ce25_pick_home_ready: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

- ce27_pick_three_stages: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 3, "failed": 0}, "failed_cases": []}.

- ce29_pump_flow_scaling: validate_code IR {"ok": false, "valid": null, "lint_summary": null, "errors": null, "error": "Traceback (most recent call last):\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 676, in <module>\n    print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))\n                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"C:\\Users\\ADMIN\\Downloads\\PLC_LIBRARY\\tools\\mcp_server.py\", line 616, in call_tool\n    return TOOLS[name][0](**(args or {}))\n           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^\nTypeError: validate_code() got an unexpected keyword argument 'ir'\n", "lint": null, "tests": {"ran": null, "passed": null, "failed": null}, "failed_cases": []}; ST {"ok": true, "valid": true, "lint_summary": {"error": 0, "warning": 0, "info": 0}, "errors": [], "error": null, "lint": [], "tests": {"ran": true, "passed": 1, "failed": 0}, "failed_cases": []}.

## Rà soát đề và xác nhận cuối
- ce13: sửa cách hiểu dải 0..1000 theo khai báo BaseFlow, Dose tối đa 2000; cập nhật IR/ST và test 501, 1000, 1001.
- Lượt xác nhận IR vừa rồi dùng nhầm khóa ir nên TypeError; chữ ký trong tools/mcp_server.py là ladder_ir. ST đã đạt 15/15 sau sửa interface. Chạy lại cả hai với khóa đúng.
- ce01_guarded_lamp: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
- ce03_guarded_relay: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
- ce05_permissive_status: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
- ce07_missing_flow: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}}
- ce09_inspection_batch: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}}
- ce11_relay_trip_memory: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}}
- ce13_ratio_dose_limit: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
- ce15_alternating_indicators: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 1}, "passed": 2, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}}
- ce17_conveyor_entry_dwell: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}}
- ce19_tank_manual_valves: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
- ce21_tank_level_plausibility: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
- ce23_motor_feedback_timeout: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 2, "failed": 0, "errors": [], "warnings": []}}
- ce25_pick_home_ready: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
- ce27_pick_three_stages: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 2}, "passed": 3, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 3, "failed": 0, "errors": [], "warnings": []}}
- ce29_pump_flow_scaling: {"IR": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}, "ST": {"ok": true, "lint": {"error": 0, "warning": 0, "info": 0}, "passed": 1, "failed": 0, "errors": [], "warnings": []}}
Tổng: IR 15/15; ST 15/15; ca kiểm thử IR 23, ST 23; vấn đề còn lại []. Đủ 45 file, đúng interface/profile, UTF-8 không BOM, dấu tiếng Việt xác nhận. Chưa compile IDE hoặc chạy PLC thật.
