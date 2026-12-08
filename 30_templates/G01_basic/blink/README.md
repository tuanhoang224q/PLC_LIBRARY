# Nhấp nháy bằng hai TON (0,5 s tắt / 0,5 s sáng)

`blink` · GĐ 6.1 nhóm cơ bản · profile `core_scan_v1` · trạng thái `software_checked`

## Dùng cho
Đèn báo nhấp nháy (lỗi, cảnh báo), còi ngắt quãng.

## Biến và ánh xạ FX3U

| Biến | Kiểu | Vai trò | FX3U | Ghi chú |
|---|---|---|---|---|
| Enable | BOOL | Input | X000 |  |
| Lamp | BOOL | Output | Y000 |  |
| CycleDone | BOOL | Nội bộ | M0 |  |
| OffTimer | TON | Timer | T0 |  |
| OnTimer | TON | Timer | T1 |  |

## Hoạt động
- Enable ON: pha tắt (OffTimer 0,5 s), sau đó pha sáng (OnTimer 0,5 s), lặp lại.
- CycleDone (bit nội bộ) báo hết pha sáng và reset OffTimer ở scan sau. Profile không cho nối ngược OnTimer.Q về OffTimer trước khi gọi như ví dụ flicker của manual.
- Enable OFF: đèn tắt ngay và cả hai timer reset.

## Rung (Ladder-IR)

| Rung | Hành động | Điều kiện / đầu vào | Ghi chú |
|---|---|---|---|
| r1 | TON OffTimer 500 ms | `(Enable AND NOT CycleDone)` | Pha tắt 0,5 s; CycleDone (scan trước) reset vòng. |
| r2 | TON OnTimer 500 ms | `OffTimer.Q` | Pha sáng 0,5 s bắt đầu khi hết pha tắt. |
| r3 | OUT CycleDone | `OnTimer.Q` | Hết pha sáng: báo reset OffTimer ở scan sau. |
| r4 | OUT Lamp | `OffTimer.Q` | Đèn sáng trong pha sáng. |

## Đấu nối và an toàn
- Mỗi pha dài preset cộng 1 scan. Với scan 100 ms trong test là 600 ms; với scan vài ms thì sai lệch không đáng kể.
- Nếu chỉ cần nhịp 1 s cố định, trên FX3U có thể dùng bit đồng hồ M8013 hoặc lệnh ALT/STMR (42ccf0ec3a21 tr.103).

## Giả định
- Profile core_scan_v1 không cho đọc Q trước khi gọi FB, nên dùng bit CycleDone (scan trước) thay vì nối ngược OnTimer.Q về OffTimer như ví dụ flicker của manual (42ccf0ec3a21 tr.103).
- Mỗi pha dài preset + 1 scan; với scan 100 ms trong test: 600 ms tắt / 600 ms sáng. Với scan vài ms sai lệch nhỏ.
- Tắt Enable làm đèn tắt ngay và reset cả hai timer.
- Địa chỉ FX3U chỉ là ví dụ; X/Y bát phân. Có thể thay bằng ALT/STMR hoặc bit đồng hồ M8013 (1 s) nếu không cần chu kỳ tuỳ chỉnh.

## File

| File | Nội dung |
|---|---|
| program.ladder.json | Nguồn chuẩn (Ladder-IR 1.0). Chỉ sửa file này rồi export lại. |
| program.st | ST, profile CODESYS Standard |
| program.fx3u.il | Mnemonic FX3U (LD/AND/OUT…) để nhập vào GX Works |
| program.plcopen.xml | PLCopen XML LD (TC6 2.01) cho CODESYS |
| siemens_lad.md | Mô tả network LAD để dựng trong TIA Portal |
| testcases.json | Kịch bản scan và bất biến |

Sinh lại sau khi sửa: `python tools/ladder_ir.py export 30_templates/G01_basic/blink/program.ladder.json --out 30_templates/G01_basic/blink`

## Kiểm thử

2 kịch bản; bất biến kiểm tra mọi scan: `NOT (Lamp AND NOT Enable)`.
- chu kỳ tắt/sáng với scan 100 ms
- tắt Enable giữa pha sáng

Chạy: `python tools/evaluate_templates.py --group G01_basic` (mô hình ST và IL phải cho cùng kết quả từng scan).
Chưa nhập/biên dịch trong GX Works, CODESYS, TIA Portal và chưa chạy trên PLC thật.

## Nguồn
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.96–101
- 42ccf0ec3a21 FX3 Programming Manual (Basic & Applied), tr.103
