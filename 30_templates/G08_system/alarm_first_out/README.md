# Bốn nguồn trip với annunciator first-out

## Chức năng

Bốn nguồn Src1–Src4 chốt Active1–Active4 ngay khi xuất hiện. Khi chưa có FirstOut, rung theo thứ tự 1, 2, 3, 4 chốt đúng một FirstOut. Nếu nhiều nguồn đến cùng scan, ưu tiên Src1 > Src2 > Src3 > Src4; nguồn đến sau chỉ chốt Active. FirstOutCode là INT 0..4 cho HMI, được cập nhật cùng scan từ các bit FirstOut.

Reset chỉ xoá toàn bộ Active và FirstOut khi có cạnh lên và cả bốn đầu vào vật lý đều thấp. Giữ Reset không lặp reset; phải nhả trước khi kích lần nữa. TripOK FALSE nếu có bất kỳ Active. MachineRun bị cắt bởi TripOK hoặc StopOK và cần StartBtn mới để chạy lại. Không có TON lọc hay timeout trong mẫu này; đầu vào giả định đã lọc nhiễu.

## Bảng I/O và địa chỉ FX3U

| Vai trò | Biến | Địa chỉ | Ý nghĩa |
|---|---|---|---|
| Input | Src1–Src4 | X000–X003 | Nguồn trip |
| Input | Reset, StartBtn, StopOK | X004–X006 | Reset, Start và dừng |
| Output | Active1–Active4 | Y000–Y003 | Trip chốt từng nguồn |
| Output | FirstOut1–FirstOut4 | Y004–Y007 | Cờ nguồn xảy ra đầu tiên |
| Output | TripOK, MachineRun | Y010–Y011 | Cho phép và lệnh chạy |
| Output INT | FirstOutCode | D0 | Mã HMI 0..4 |
| Internal | ResetPulse, StartPulse, PrevReset, PrevStart | M0–M3 | Cạnh lên và nhớ scan |
| Internal | AllClear, AnyTrip | M4–M5 | Nguồn đã hết và tổng trip |

## Giả định và bất biến an toàn

Mẫu học tập/sa bàn, scan_ms 100 ms, đọc đầu vào mỗi scan. Các bit và timer không retentive theo cold_nonretentive. StopOK TRUE khi khoẻ. Mạch E-Stop và bảo vệ an toàn độc lập nằm ngoài phạm vi. MachineRun chỉ được TRUE khi StopOK và TripOK TRUE, không tự chạy lại sau trip. Nút cạnh lên được giả định đã xử lý dội tại phần cứng/HMI.

## Hạn chế và mức kiểm chứng

software_checked. Đã kiểm schema Ladder-IR, xuất ST, FX3U IL, PLCopen XML, mô tả Siemens LAD, mô hình scan và mutation. Chưa biên dịch trong IDE, chạy PLC thật hoặc xác nhận thiết bị đấu nối. Địa chỉ chỉ phục vụ sa bàn.

## Lệnh kiểm tra

```powershell
$env:PYTHONIOENCODING='utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/alarm_first_out/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/alarm_first_out/program.ladder.json --out 30_templates/G08_system/alarm_first_out
python tools/evaluate_templates.py --group G08_system --only alarm_first_out --no-report
python tools/mutate_templates.py --group G08_system --only alarm_first_out --targets "^(Active[1-4]|FirstOut[1-4]|TripOK|MachineRun|AnyTrip|AllClear|ResetPulse|StartPulse)$"
```
