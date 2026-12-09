# Trung bình trượt bốn mẫu REAL

`moving_average_4` - GĐ 6.4 - S37 luồng B - `analog_v1` - `software_checked`

## Dùng cho
Trung bình trượt 4 mẫu REAL không cần array; triển khai trên PLC nhỏ với các thanh ghi nhớ và bộ đếm 4 xung.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Reset | BOOL | input | X001 |
| SignalValid | BOOL | input | X002 |
| X | REAL | input | D0 |
| Avg | REAL | output | D2 |
| Ready | BOOL | output | Y000 |
| S0 | REAL | internal | D4 |
| S1 | REAL | internal | D6 |
| S2 | REAL | internal | D8 |
| S3 | REAL | internal | D10 |
| Pair01 | REAL | internal | D12 |
| Pair23 | REAL | internal | D14 |
| Sum4 | REAL | internal | D16 |
| TimerDone | BOOL | internal | M0 |
| SamplePulse | BOOL | internal | M1 |
| SampleTimer | TON | instance | T0 |
| SampleCount | CTU | instance | C0 |

**Module và dải RAW giả định.** FX3U-4AD input mode 4, dòng 4-20 mA tương ứng digital raw 0..4000 theo manual trang PDF 98. Input mode 3 cùng dòng 4-20 mA lại có raw 0..16000; phải xác nhận mode, wiring và đứt dây trên thiết bị. Mẫu này nhận X là REAL đã chuyển đổi từ raw sang đơn vị kỹ thuật ở lớp I/O. D0 trong bản đồ chỉ là thanh ghi ví dụ cho REAL đã xử lý; D0 không tự cập nhật từ buffer memory module. SignalValid là cờ từ tầng tiền xử lý raw/đứt dây, FALSE chặn xung, giữ mẫu và giữ kết quả.

## Công thức và rung
Trên mỗi SamplePulse, **đúng thứ tự rung** `S3:=S2; S2:=S1; S1:=S0; S0:=X`, sau đó `Avg := ((S0+S1)+(S2+S3))/4.0`. Nếu đảo chiều dịch, giá trị lịch sử sẽ bị ghi đè. CTU C0 đạt 4 xung thì Ready TRUE. Trước Ready, các ô chưa có mẫu vẫn là 0 (zero padding); không chia cho số mẫu hiện có.

| Rung | Hành động |
|---|---|
| r1 | TON 100 ms, tự reset một scan sau khi Q lên. |
| r2 | Lưu Q của TON cho scan tiếp theo. |
| r3 | Xung lấy mẫu một scan. |
| r4 | CTU đếm cạnh xung, đạt 4 mới Ready. |
| r5 | Dịch S3 := S2 theo thứ tự rung. |
| r6 | Dịch S2 := S1 theo thứ tự rung. |
| r7 | Dịch S1 := S0 theo thứ tự rung. |
| r8 | Dịch S0 := X theo thứ tự rung. |
| r9 | Reset S0 về 0. |
| r10 | Reset S1 về 0. |
| r11 | Reset S2 về 0. |
| r12 | Reset S3 về 0. |
| r13 | Cộng hai mẫu mới. |
| r14 | Cộng hai mẫu cũ. |
| r15 | Tổng cửa sổ bốn mẫu. |
| r16 | Chia hằng 4.0 khác 0. |
| r17 | Reset Avg về 0. |
| r18 | Ready sau bốn cạnh lên, reset bởi CTU. |

## An toàn, giả định và giới hạn
Reset xóa S0..S3, Avg và CTU; Enable FALSE hoặc SignalValid FALSE giữ các mẫu. Mẫu DIV dùng mẫu số hằng 4.0 > 0 nên không có đường chia 0. Hàm là bộ lọc FIR đều, sẽ gây trễ và không chẩn đoán giá trị analog bất thường.
Điểm lấy mẫu dùng TON T0 preset 100 ms gọi mỗi scan, bit TimerDone ở scan trước làm ngắt IN một scan khi Q lên. Ở mô hình scan 100 ms lý tưởng, xung ở scan 2, 5, 8, ... nên **Ts hiệu dụng = 300 ms**. Tần số quét thực tế, jitter và timer phần cứng cần đo và thiết kế lại khi dùng thật.
Logic ứng dụng là thiết kế nội bộ cho giáo dục. Giá trị X sai, mất tín hiệu, quá dải hoặc đứt dây phải được chẩn đoán ở phần tiền xử lý và đặt SignalValid FALSE; không dùng kết quả mẫu làm chức năng an toàn.

## Ánh xạ sang hãng thật
- FX3U dùng 4 cặp D REAL và DEMOV/DEADD/DEDIV, TON T0, CTU C0. FX5 dùng MOV/ADD/DIV REAL và timer/counter trong GX Works3.
- S7-1200 đọc raw qua NORM_X/SCALE_X theo module, dùng các tag REAL, TON/CTU.
- CODESYS dùng TON và CTU Standard, phép REAL, giữ nguyên thứ tự dịch và scan.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn; `testcases.json` mô tả case/invariants. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được exporter tạo tự động.
`python tools/ladder_ir.py export 30_templates/G04_analog/moving_average_4/program.ladder.json --out 30_templates/G04_analog/moving_average_4`

## Kiểm thử
Test đủ 4 xung, Ready, giá trị trượt thứ 5, số âm, giữ khi Enable FALSE hoặc SignalValid FALSE mô phỏng raw ngoài dải/đứt dây, Reset và đếm lại; REAL dùng tolerance tuyệt đối.
`python tools/ladder_ir.py validate 30_templates/G04_analog/moving_average_4/program.ladder.json`
`python tools/evaluate_templates.py --group G04_analog --only moving_average_4 --no-report`
XSD TC6 2.01 chạy bằng `tools/evaluate_ladder_xml.ps1`. Chỉ software_checked trên mô hình ST/IL, chưa IDE hoặc PLC thật.

## Nguồn (doc_id + trang PDF 1-based đã đọc)
- `42ccf0ec3a21`, tr.100-101: TON FX3, tick và reset.
- `42ccf0ec3a21`, tr.507-510: toán REAL EADD/ESUB/EMUL/EDIV.
- `0c230f03bb59`, tr.98: FX3U-4AD input mode 4, 4-20 mA tương ứng raw 0..4000.
- `22256a8f4e25`, tr.1296–1298 (mục 18.4 Damping adjustments): damping của transmitter là lọc thông thấp bậc một; bản số dùng thuật toán có hằng thời gian chỉnh được; damping quá lớn làm tín hiệu trễ. Không phải công thức PLC. (S37: Claude thay trang 439, vốn là mạch lọc LR điện, bằng mục này.)

Phương trình rời rạc, cửa sổ 4 mẫu, timing và xử lý Reset do nhóm tự thiết kế.
