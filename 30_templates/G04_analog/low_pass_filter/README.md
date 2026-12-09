# Lọc thông thấp IIR bậc một theo xung TON

`low_pass_filter` - GĐ 6.4 - S37 luồng B - `analog_v1` - `software_checked`

## Dùng cho
Lọc tín hiệu REAL bằng IIR bậc 1, nạp nhanh trạng thái khi Init/Reset. Dùng để khảo sát đáp ứng bước trên sa bàn.

## Biến và ánh xạ FX3U
| Biến | Kiểu | Vai trò | FX3U ví dụ |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Reset | BOOL | input | X001 |
| SignalValid | BOOL | input | X002 |
| X | REAL | input | D0 |
| AlphaRequest | REAL | input | D2 |
| Y | REAL | output | D4 |
| Alpha | REAL | internal | D6 |
| Delta | REAL | internal | D8 |
| WeightedDelta | REAL | internal | D10 |
| Initialized | BOOL | internal | M0 |
| InitNow | BOOL | internal | M1 |
| TimerDone | BOOL | internal | M2 |
| SamplePulse | BOOL | internal | M3 |
| SampleTimer | TON | instance | T0 |

**Module và dải RAW giả định.** FX3U-4AD input mode 4, dòng 4-20 mA tương ứng digital raw 0..4000 theo manual trang PDF 98. Input mode 3 cùng dòng 4-20 mA lại có raw 0..16000; phải xác nhận mode, wiring và đứt dây trên thiết bị. Mẫu này nhận X là REAL đã chuyển đổi từ raw sang đơn vị kỹ thuật ở lớp I/O. D0 trong bản đồ chỉ là thanh ghi ví dụ cho REAL đã xử lý; D0 không tự cập nhật từ buffer memory module. SignalValid là cờ từ tầng tiền xử lý raw/đứt dây, FALSE chặn xung, giữ mẫu và giữ kết quả.

## Công thức và rung
`Y := Y + Alpha * (X - Y)` tại xung SamplePulse. Chỉ chấp nhận `0 < Alpha <= 1`; `Alpha` là REAL internal initial 0.5, lấy yêu cầu `AlphaRequest` REAL đầu vào để thử Alpha=1. Reset hoặc scan cold-start gán Y := X; giữa các xung Y được giữ.

| Rung | Hành động |
|---|---|
| r1 | TON 100 ms, tự reset một scan sau khi Q lên. |
| r2 | Lưu Q của TON cho scan tiếp theo. |
| r3 | Xung lấy mẫu một scan. |
| r4 | Reset hoặc chưa khởi tạo. |
| r5 | Khởi tạo lại Y bằng X khi chất lượng tín hiệu tốt. |
| r6 | Chép hệ số cài đặt vào Alpha nội bộ. |
| r7 | Delta = X - Y khi xung và Alpha hợp lệ. |
| r8 | Alpha * Delta. |
| r9 | Y = Y + Alpha * (X - Y). |
| r10 | Đánh dấu đã khởi tạo khi tín hiệu hợp lệ. |

## An toàn, giả định và giới hạn
Reset có ưu tiên khởi tạo khi SignalValid TRUE; nếu chất lượng xấu thì giữ Y. Enable FALSE hoặc SignalValid FALSE reset TON và giữ Y. Nếu AlphaRequest ngoài (0,1], không cập nhật Y, cần báo lỗi tham số ở tầng tích hợp.
Điểm lấy mẫu dùng TON T0 preset 100 ms gọi mỗi scan, bit TimerDone ở scan trước làm ngắt IN một scan khi Q lên. Ở mô hình scan 100 ms lý tưởng, xung ở scan 2, 5, 8, ... nên **Ts hiệu dụng = 300 ms**. Tần số quét thực tế, jitter và timer phần cứng cần đo và thiết kế lại khi dùng thật.
Logic ứng dụng là thiết kế nội bộ cho giáo dục. Giá trị X sai, mất tín hiệu, quá dải hoặc đứt dây phải được chẩn đoán ở phần tiền xử lý và đặt SignalValid FALSE; không dùng kết quả mẫu làm chức năng an toàn.

## Ánh xạ sang hãng thật
- FX3U dùng cặp D REAL và DEADD/DESUB/DEMUL, timer T0 100 ms. FX5 dùng REAL arithmetic, TON trong GX Works3 với vùng biến phù hợp.
- S7-1200 chuẩn hóa đầu vào bằng NORM_X/SCALE_X khi module cấp raw rồi dùng SUB/MUL/ADD REAL và TON.
- CODESYS dùng TON Standard và phép toán REAL ST, giữ nguyên scan order và điều kiện EN.

## File và sinh lại
`program.ladder.json` là nguồn chuẩn; `testcases.json` mô tả case/invariants. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` được exporter tạo tự động.
`python tools/ladder_ir.py export 30_templates/G04_analog/low_pass_filter/program.ladder.json --out 30_templates/G04_analog/low_pass_filter`

## Kiểm thử
Test đáp ứng bước, 4 lần hội tụ, Alpha=1, Reset, Enable FALSE, SignalValid FALSE mô phỏng raw ngoài dải/đứt dây, Alpha=0 và Alpha ngoài dải; giá trị REAL có dung sai tuyệt đối.
`python tools/ladder_ir.py validate 30_templates/G04_analog/low_pass_filter/program.ladder.json`
`python tools/evaluate_templates.py --group G04_analog --only low_pass_filter --no-report`
XSD TC6 2.01 chạy bằng `tools/evaluate_ladder_xml.ps1`. Chỉ software_checked trên mô hình ST/IL, chưa IDE hoặc PLC thật.

## Nguồn (doc_id + trang PDF 1-based đã đọc)
- `42ccf0ec3a21`, tr.100-101: TON FX3, tick và reset.
- `42ccf0ec3a21`, tr.507-510: toán REAL EADD/ESUB/EMUL/EDIV.
- `0c230f03bb59`, tr.98: FX3U-4AD input mode 4, 4-20 mA tương ứng raw 0..4000.
- `22256a8f4e25`, tr.1296–1298 (mục 18.4 Damping adjustments): damping của transmitter là lọc thông thấp bậc một; bản số dùng thuật toán có hằng thời gian chỉnh được; damping quá lớn làm tín hiệu trễ. Không phải công thức PLC. (S37: Claude thay trang 439, vốn là mạch lọc LR điện, bằng mục này.)

Phương trình rời rạc, cửa sổ 4 mẫu, timing và xử lý Reset do nhóm tự thiết kế.
