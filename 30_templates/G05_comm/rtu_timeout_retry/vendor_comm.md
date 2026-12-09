# Nối driver Modbus RTU với lệnh hãng

Ví dụ mô phỏng giao dịch unicast trên RS-485. Driver chịu trách nhiệm cấu hình cổng, đóng khung, kiểm CRC, giám sát thiết bị, chuẩn hóa tín hiệu `DrvBusy`, `DrvDone`, `DrvError` và sao chép dữ liệu đọc vào `ReadWord` hoặc `ReadWord1/2`. Các địa chỉ trong ví dụ chỉ là giả định của sa bàn. Cần kiểm cấu hình cổng, địa chỉ slave, firmware và đúng module trước khi thử trong IDE.

## Bảng chân và nguồn

| Hãng | Lệnh/chân | Chức năng | Nguồn PDF |
|---|---|---|---|
| FX3U | `ADPRW(EN,s,s1,s2,s3,s4)` | `s` slave, `s1` function, `s2` địa chỉ, `s3` count, `s4` dữ liệu đầu/đích; EN/ENO | `2276624772d5` tr.726-727 |
| FX3U | `ADPRW` function 03/04/06 | Đọc holding/input register, ghi một register | `2276624772d5` tr.727 |
| FX5 | `ADPRW(EN,s1,s2,s3,s4,s5,d1,d2)` dạng 6 operands | slave, function, tham số, buffer và ba bit trạng thái tại `d2` | `31932c6bc71b` tr.1113-1114 |
| FX5 | `ADPRW_8` | Dạng kênh nhiều channel, chân `n` chọn kênh | `31932c6bc71b` tr.1115 |
| S7-1200 | `MB_COMM_LOAD` `REQ`, `PORT`, `BAUD`, `PARITY`, `MB_DB`, `DONE`, `ERROR`, `STATUS` | Cấu hình RS-485 một lần trước MB_MASTER; tham số cổng phải kiểm theo phiên bản | `2858fe1bb0a9` tr.1068-1071, cần kiểm phần chân chưa mở |
| S7-1200 | `MB_MASTER` `REQ`, `MB_ADDR`, `MODE`, `DATA_ADDR`, `DATA_LEN`, `DATA_PTR` | Gửi transaction RTU | `2858fe1bb0a9` tr.1071-1074 |
| S7-1200 | `MB_MASTER` `DONE`, `BUSY`, `ERROR`, `STATUS` | DONE/ERROR chỉ một scan, STATUS hợp lệ lúc ERROR | `2858fe1bb0a9` tr.1072 |

## FX3U - minh họa Ladder/ST

Theo `2276624772d5` tr.726-727, ADPRW dùng được FX3U/FX3UC từ firmware 2.40 và không trộn ADPRW với RS/RS2/IVRD chung cổng. Module `FX3U-485ADP-MB` là cấu hình dự kiến của ví dụ, **cần kiểm** tương thích CPU/module tại project vì trang manual đã đọc chưa xác nhận model module. Pseudocode nối một transaction (địa chỉ 0-based):

```text
WHEN DrvReq AND NOT transaction_started:
    ADPRW(EN, slave, function_code, start_address, count, buffer_D)
    transaction_started := TRUE
WHILE transaction_started:
    read communication status / completion flags (cần kiểm mapping theo module)
ON terminal_status:
    DrvDone := success for one scan
    DrvError := failure for one scan
    transaction_started := FALSE
```

Đừng đồng nhất `ENO` với `DrvDone` khi chưa kiểm trạng thái hoàn tất thực tế. Driver cần chặn phát lại nếu `DrvReq` vẫn TRUE.

## FX5 - minh họa

`31932c6bc71b` tr.1113-1115 xác nhận ADPRW sáu operands có trạng thái ba bit tại `d2` và dạng tám operands dùng `ADPRW_8` chọn kênh. Driver lấy trạng thái đang truyền/hoàn thành bình thường/lỗi, tạo xung Done/Error một scan rồi chờ Req về FALSE trước khi nhận giao dịch tiếp theo. Khả năng MODBUS RTU/CRC và function 03/04/06 được xác nhận tại `59d55abddfe3` tr.540. Thứ tự bit `d2` cụ thể **cần kiểm** trên cấu hình CPU, không đoán vị trí bit.

```text
IF launch_edge THEN
    (* minh họa chữ ký tham số từ manual *)
    ENO := ADPRW(EN, Slave, Function, Address, Count, Buffer, StatusBits);
END_IF;
(* Chuẩn hóa StatusBits thành DrvBusy/Done/Error sau khi kiểm tài liệu CPU. *)
```

## S7-1200 - minh họa SCL

`2858fe1bb0a9` tr.1070-1073 yêu cầu chạy MB_COMM_LOAD khởi tạo cổng trước MB_MASTER, liên tục gọi MB_MASTER trong program-cycle OB cho tới DONE/ERROR. `MB_MASTER.REQ` TRUE sau completion có thể phát request tiếp, nên adapter phải tạo xung một scan dù `DrvReq` giữ mức. Chỉ một instance DB chung trên mỗi port. Với `DATA_ADDR=40001`, `MODE=0` là đọc FC03; `MODE=1` và một word là ghi FC06 (`2858fe1bb0a9` tr.1073-1074).

```scl
"MB_MASTER_DB"(
    REQ := DriverStartPulse,
    MB_ADDR := Slave,
    MODE := Mode,
    DATA_ADDR := DataAddress,
    DATA_LEN := 1,
    DATA_PTR := DataBuffer,
    DONE => NativeDone,
    BUSY => NativeBusy,
    ERROR => NativeError,
    STATUS => NativeStatus);
DrvDone := NativeDone;
DrvError := NativeError;
DrvBusy := NativeBusy;
```

Native STATUS kiểu WORD, còn `DrvErrCode` là INT ở IR. Muốn giữ nguyên mã hex trên 32767 phải thiết kế ánh xạ/diễn giải riêng, **cần kiểm**. MB_COMM_LOAD có `RETRIES` nội bộ (`2858fe1bb0a9` tr.1071); mẫu retry ứng dụng giả định driver đã tắt retry nội bộ hoặc ghi rõ tổng số lần thử thực tế. Timeout ứng dụng phải lớn hơn thời gian tối đa của giao dịch driver khi triển khai.

## CODESYS

**Chưa có nguồn trong kho** cho manual Modbus CODESYS. Chỉ nối giao diện trừu tượng sau khi xác minh FB/tên chân trên phiên bản thư viện được chọn; không suy đoán tên FB.

## Khác biệt thời gian

`85a91e278b26` tr.13 quy định khoảng im lặng RTU t3.5 và tr.10 giải thích turnaround sau broadcast. TON 200 ms trong chương trình là nhịp poll tầng ứng dụng 100 ms/scan, không thay cơ chế timing microsecond và turnaround trong driver. Địa chỉ 0 broadcast không dùng vì không có phản hồi (`85a91e278b26` tr.7-8). Đọc lỗi ngoại lệ của Modbus theo `f80d0d7132fd` tr.47-48.
