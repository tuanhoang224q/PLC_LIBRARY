# vfd_status_word_decode - GĐ 6.6 - S39 luồng B - analog_v1 - software_checked

## Dùng cho

Sa bàn giải mã đủ 16 bit của status word nhận từ driver. Các nhãn trạng thái trên bit 0–4 là **quy ước mô phỏng có thể cấu hình**. Cần manual VFD để gán nhãn lên bit thực của `STATUS1`/`Status`.

## Biến và ánh xạ FX3U

`program.ladder.json` → `bindings.mitsubishi_fx3u` có ánh xạ đầy đủ. `Always`, `CommOK` là BOOL input X; `StatusWord` là INT input D (mẫu bit 16-bit raw). `UnsignedStatus` là DINT output D chiếm hai word. `Ready`, `Running`, `Fault`, `Warning`, `AtSetpoint`, `Bit5`…`Bit15` là BOOL output Y. `Quotient`, `Half`, `Twice`, `Remainder` là DINT nội bộ, mỗi biến hai D. `Always` do adapter cấp TRUE khi task chạy.

## Giao diện biến tần trừu tượng

Adapter cập nhật `StatusWord` và `CommOK` đầu mỗi scan 100 ms. `StatusWord` phản ánh **lần đọc thành công gần nhất** và giữ nguyên khi mất liên lạc; `CommOK=FALSE` khiến toàn bộ bit status output FALSE để không dùng dữ liệu cũ. `UnsignedStatus` vẫn biểu diễn bit-pattern raw nhằm phục vụ chẩn đoán, chỉ có nghĩa khi `CommOK=TRUE`. `DrvRunning`, `DrvFault`, `FreqOut` và các trạng thái sử dụng bởi ứng dụng khác được adapter dẫn xuất từ bit đã đối chiếu manual và cập nhật theo mỗi poll. Không có Req/Done/Error trong mẫu này, driver chịu hoàn toàn chu kỳ poll và timeout. Với driver có Done/Error xung, chỉ chép word mới khi Done hợp lệ và giữ `CommOK` theo tuổi dữ liệu.

| Bit quy ước | Output | Nguồn xác nhận trạng thái logic | Bit native |
|---|---|---|---|
| 0 | Ready | S7-1200 xuất `INHIBIT`, `RUN_EN`; `2858fe1bb0a9` tr.924 | Cần manual biến tần |
| 1 | Running | S7-1200 `RUN_EN`, S7-200 SMART `Run_EN`; `2858fe1bb0a9` tr.924, `e01b21f7169d` tr.581 | Cần manual biến tần |
| 2 | Fault | S7-1200 `FAULT`, S7-200 SMART `Fault`; `2858fe1bb0a9` tr.924, `e01b21f7169d` tr.582 | Cần manual biến tần |
| 3 | Warning | Chỉ là nhãn mô phỏng | Cần manual biến tần |
| 4 | AtSetpoint | Chỉ là nhãn mô phỏng | Cần manual biến tần |
| 5–15 | Bit5…Bit15 | Bit thô để đối chiếu | Cần manual biến tần |

S7-200 SMART mô tả `Status` là raw status word có hình trạng thái trong manual `e01b21f7169d` tr.581; bản trích text kho không chứa hình mapping bit. Vì vậy không suy ra vị trí bit từ tên chân thư viện.

## Logic theo rung

Rung đầu `INT_TO_DINT(StatusWord)`; nếu âm cộng 65536 để được số không âm từ 0 đến 65535. Với bit thứ `i` (0–15), rung `Quotient := UnsignedStatus DIV 2^i`; `Half := Quotient DIV 2`; `Twice := Half × 2`; `Remainder := Quotient - Twice`. BOOL thứ `i` TRUE khi `CommOK` và `Remainder=1`. Toàn bộ phép chia có mẫu số hằng khác 0; phép tính trên DINT không âm, không có lệnh bit-in-word hoặc phép toán REAL.

## An toàn, giả định và giới hạn

Tất cả BOOL mất hiệu lực khi `CommOK=FALSE`. Không suy đoán `Ready` chỉ từ `Running`; tất cả cờ là bit thô riêng. Dữ liệu giữ giá trị cũ khi mất liên lạc chỉ để chẩn đoán, không tạo lệnh chạy. Logic stop, FaultReset, khóa chiều, kẹp tần số và chống tự khởi động thuộc tầng điều khiển ứng dụng. Mẫu này chỉ giải mã phản hồi trên sa bàn; E-stop/STO độc lập bằng phần cứng.

## Ánh xạ sang hãng thật

`vendor_drive.md` nêu Mitsubishi FR IVCK/IVDR và mã monitor, S7-1200 `STATUS1` cùng S7-200 SMART `Status`, Veichi VC MODRW và Inovance. Địa chỉ thanh ghi, bit status, scaling phải lấy từ manual đúng model VFD.

## File và sinh lại

Nguồn `program.ladder.json`, kiểm thử `testcases.json`. Bốn file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ do lệnh sau sinh:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_status_word_decode/program.ladder.json --out 30_templates/G06_drive/vfd_status_word_decode
```

## Kiểm thử

Kiểm đủ từng bit 0–15, các word 0, 1, -32768 (0x8000), -1 (0xFFFF), 0x5555, 0xAAAA, lỗi và phục hồi `CommOK`. Invariants kiểm dải unsigned và các cờ khi mất truyền thông. Mức xác nhận `software_checked`.
