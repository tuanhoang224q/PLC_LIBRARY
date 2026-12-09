# T2 - Nhat ky tra cuu

Khoi tao truoc khi tra cuu.
list_sources: OK; Skill, checklist, safety read. rg unavailable; using Select-String.
- I02: get_instruction {'family': 'FX5', 'mnemonic': 'ZCP'}, exit=0.
- I05: get_instruction {'family': 'iec', 'mnemonic': 'R_TRIG'}, exit=0.
- I08: get_instruction {'family': 'FX5', 'mnemonic': 'ALT'}, exit=0.
- I11: get_instruction {'family': 'FX5', 'mnemonic': 'BMOV'}, exit=0.
- I14: get_instruction {'family': 'FX5', 'mnemonic': 'BCD'}, exit=0.
- A02: map_address {'family': 'FX3U', 'address': 'X18'}, exit=0.
- A05: map_address {'family': 'FX2N', 'address': 'D7999'}, exit=0.
I02/I05/I08/I11/I14: get_instruction ZCP/R_TRIG/toggle/BMOV/BCD thành công; R_TRIG trả nhiều hãng, chọn IEC; toggle trả ALT trước ALTP/FF, cần chọn theo cạnh.
A02: map_address X18 báo hậu tố bát phân sai, không kèm nguồn; X17 trả nguồn đúng. rg không có; PowerShell làm mất dấu nháy JSON khi gọi trực tiếp, đã sửa cách truyền tham số.
- I08: get_instruction {'family': 'FX5', 'mnemonic': 'ALTP'}, exit=0, 1 .
- A02: map_address {'family': 'FX3U', 'address': 'X17'}, exit=0, 1 .
- A08: map_address {'family': 'FX1N', 'address': 'T200'}, exit=0, 1 .
- A11: map_address {'family': 'FX3U', 'address': 'D8000'}, exit=0, 1 .
- C03: get_instruction {'family': 'S7-1200', 'mnemonic': 'TON'}, exit=0, 2 .
- C06: get_instruction {'family': 'S7-1200', 'mnemonic': 'CTU'}, exit=0, 1 .
- M01: search_manual {'query': 'CRC calculation', 'limit': 4}, exit=1, parse/error.
- K01: get_template {'query': 'motor start stop', 'limit': 3}, exit=0, 3 .
- K04: get_template {'query': 'counter products', 'limit': 3}, exit=0, 3 .
- K07: get_template {'query': 'axis power absolute', 'limit': 3}, exit=0, 3 .
- K01: get_template {'template_id': 'motor_start_stop'}, exit=0, OK .
- K04: get_template {'template_id': 'product_counter'}, exit=0, OK .
- K07: get_template {'template_id': 'axis_move_absolute_handshake', 'formats': ['readme']}, exit=0, OK .
- K04: get_instruction {'family': 'iec', 'mnemonic': 'CTU'}, exit=0, 1 .
- K07: get_instruction {'family': 'plcopen', 'mnemonic': 'MC_Power'}, exit=0, 1 .
- K07: get_instruction {'family': 'plcopen', 'mnemonic': 'MC_MoveAbsolute'}, exit=0, 1 .
- B03: get_instruction {'family': 'plcopen', 'mnemonic': 'MC_Halt'}, exit=0, 1 .
- B06: get_instruction {'family': 'FX5', 'mnemonic': 'FMOV'}, exit=0, 1 .
- B09: get_instruction {'family': 'S7-1200', 'mnemonic': 'NORM_X'}, exit=0, 1 .
- B12: get_instruction {'family': 'Veichi', 'mnemonic': 'DRVA'}, exit=0, 1 .
- B15: get_instruction {'family': 'FP0R', 'mnemonic': 'KP'}, exit=0, 1 .
A05/A08/A11: map_address D7999/T200/D8000 đúng dòng, thành công; nguồn trả theo cả bảng, cần chọn trang liên quan.
C03/C06: get_instruction TON/CTU S7-1200 thành công; TON có dạng box và coil.
M01: search_manual CRC Modbus RTU thất bại do sqlite3.OperationalError: unable to open database file (call 730724). Dùng tracking/registry.csv xác định 85a91e278b26, đọc 10_processed/text/18_COMMUNICATION/85a91e278b26.md theo marker page 14,39, thành công. Gọi CLI qua subprocess list argv để tránh PowerShell làm mất dấu nháy và cắt chuỗi có dấu cách.
- M01: search_manual SQLite unable to open database file; fallback registry.csv and 10_processed/text/18_COMMUNICATION/85a91e278b26.md, pages 14-15,39-41 verified.
- A02: invalid X18 result has no sources; queried X17 for source and radix.
- K04: get_instruction {'family': 'iec', 'mnemonic': 'CTU'}, exit=0, 1 .
- K07: get_instruction {'family': 'plcopen', 'mnemonic': 'MC_Power'}, exit=0, 1 .
- K07: get_instruction {'family': 'plcopen', 'mnemonic': 'MC_MoveAbsolute'}, exit=0, 1 .
- B03: get_instruction {'family': 'plcopen', 'mnemonic': 'MC_Halt'}, exit=0, 1 .
- B06: get_instruction {'family': 'FX5', 'mnemonic': 'FMOV'}, exit=0, 1 .
- B09: get_instruction {'family': 'S7-1200', 'mnemonic': 'NORM_X'}, exit=0, 1 .
- B12: get_instruction {'family': 'Veichi', 'mnemonic': 'DRVA'}, exit=0, 1 .
- B18: map_address {'family': 'FX1N', 'address': 'T246'}, exit=0, 1 .
- B21: map_address {'family': 'FX3U', 'address': 'M1024'}, exit=0, 1 .
- B24: map_address {'family': 'FP0R C32', 'address': 'DT100'}, exit=0, 1 .
- B27: map_address {'family': 'SR30', 'address': 'AIW4'}, exit=0, 1 .
- B30: get_instruction {'family': 'FX5', 'mnemonic': 'RST'}, exit=0, 1 .
- B30: get_instruction {'family': 'Veichi', 'mnemonic': 'RST'}, exit=0, 1 .
- B30: get_instruction {'family': 'CP1E', 'mnemonic': 'RSET'}, exit=0, 1 .
- B33: get_instruction {'family': 'FX5', 'mnemonic': 'LDF'}, exit=0, 1 .
- B33: get_instruction {'family': 'Veichi', 'mnemonic': 'LDF'}, exit=0, 1 .
- B33: get_instruction {'family': 'CP1E', 'query': 'falling edge load', 'limit': 4}, exit=0, 4 .
- B36: get_instruction {'family': 'iec', 'mnemonic': 'XOR'}, exit=0, 1 .
- B36: get_instruction {'family': 'S7-1200', 'mnemonic': 'XOR'}, exit=0, 2 .
- B39: get_instruction {'family': 'plcopen', 'mnemonic': 'MC_ReadActualPosition'}, exit=0, 1 .
- K01: map_address {'family': 'FX3U', 'address': 'X0'}, exit=0, 1 .
- K01: map_address {'family': 'FX3U', 'address': 'X1'}, exit=0, 1 .
- K01: map_address {'family': 'FX3U', 'address': 'Y0'}, exit=0, 1 .
- K01: map_address {'family': 'FX3U', 'address': 'M0'}, exit=0, 1 .
- B33: queried CP1E %LD, LD, LD NOT to distinguish contact from DIFD coil. B39: checked page 73 extracted text. K04: fetched IR/testcase syntax.
