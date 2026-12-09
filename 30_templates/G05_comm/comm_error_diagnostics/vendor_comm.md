# Nối lớp chẩn đoán với driver Modbus hãng

Đầu ra của driver được chuẩn hóa thành `DrvDone`, `DrvError`, `ErrClass` ở ảnh input của chương trình chẩn đoán, và lớp request chịu trách nhiệm một giao dịch tại một thời điểm. Mẫu chỉ chạy sau khi driver cập nhật các tín hiệu này. Các minh họa dưới đây là pseudocode ST/LAD kết nối, cần chuyển thành lệnh/FB thực tế của phiên bản IDE trước khi build.

## Bảng chuẩn hóa sự kiện và mã nguyên gốc

| Hãng và lệnh | Sự kiện/mã hãng đã đọc | ErrClass của ứng dụng | Nguồn PDF |
|---|---|---|---|
| Modbus exception | exception 01 / 02 / 03 / 04 | 1 / 2 / 3 / 4 | `f80d0d7132fd` tr.47-48 |
| S7-1200 `MB_MASTER` RTU | STATUS `W#16#80C8`, slave timeout | 10 | `2858fe1bb0a9` tr.1076 |
| S7-1200 `MB_MASTER` RTU | `80E1` parity, `80E2` framing | 11 | `2858fe1bb0a9` tr.1076 |
| S7-1200 `MB_MASTER` RTU | `8180` invalid port/MB_COMM_LOAD, `8186` station address, `8189` data address, `818B` pointer size, `818C` pointer/blocked timeout | 20 | `2858fe1bb0a9` tr.1076 |
| S7-1200 `MB_MASTER` RTU | `8200` port busy | khác, cần kiểm chiến lược retry | `2858fe1bb0a9` tr.1076 |
| S7-1200 `MB_CLIENT` TCP | ERROR một scan, STATUS chỉ hợp lệ cùng scan | Phải tra STATUS theo bảng của MB_CLIENT trước khi map | `2858fe1bb0a9` tr.1053-1054 |
| FX5 Modbus serial | `7309H` slave response timeout | 10 | `59d55abddfe3` tr.866 |
| FX5 Modbus serial | `7304H` CRC, `7010H` parity/overrun/framing | 11 | `59d55abddfe3` tr.865 |
| FX5 Modbus serial | `730AH` exception response, byte thấp của chi tiết lỗi là exception code | 1..4 nếu byte thấp 01H..04H; khác = unknown | `59d55abddfe3` tr.866; `f80d0d7132fd` tr.48 |
| FX5 Modbus serial | `730DH` invalid broadcast, `730EH` illegal request data, `7311H` duplicated port | 20 theo chính sách cấu hình ứng dụng | `59d55abddfe3` tr.866 |
| FX5 Modbus serial | `730BH` station mismatch, `730CH` function mismatch | unknown, cần kiểm | `59d55abddfe3` tr.866 |
| S7-200 SMART Modbus TCP | error #1..4 = exception 01..04 | 1..4 | `e01b21f7169d` tr.528 |
| S7-200 SMART Modbus TCP | 161 length, 162/163 buffer area/size, 164 table memory | 20 theo chính sách cấu hình ứng dụng | `e01b21f7169d` tr.528 |
| S7-200 SMART Modbus TCP | 173 partner refused/dropped connection | unknown (cần kiểm timeout policy) | `e01b21f7169d` tr.528 |
| FX3U `ADPRW` | Lệnh `ADPRW(EN,s,s1,s2,s3,s4)` với địa chỉ slave và command code | Mã lỗi cụ thể chưa xác minh trong các trang đã đọc, cần kiểm | `2276624772d5` tr.726-729 |

Mã hãng ở dạng `16#8xxx` là WORD 16 bit không dấu. Nếu đưa nguyên bit-pattern vào `INT` 16 bit thì có thể thành số âm. Driver phải so sánh ở kiểu WORD/UINT hoặc chuẩn hóa bit-pattern trước, rồi chỉ truyền giá trị `ErrClass` dương 0, 1..4, 10, 11, 20 hoặc mã unknown đã thống nhất.

## Chân và điều kiện gọi đã đọc

| Lệnh | Chân/ý nghĩa cần nối | Nguồn PDF |
|---|---|---|
| FX3U `ADPRW` | `EN`, `s` địa chỉ slave, `s1` command, `s2/s3/s4` tham số, `ENO` trạng thái thực thi | `2276624772d5` tr.726 |
| FX3U `ADPRW` | FX3U/FX3UC từ version 2.40; không dùng chung cổng với RS/RS2 hoặc IVCK/IVRD/IVWR… | `2276624772d5` tr.727 |
| S7-1200 `MB_CLIENT` | `REQ`, `DISCONNECT`, `CONNECT_ID`, `IP_OCTET_1..4`, `IP_PORT`, `MB_MODE`, `MB_DATA_ADDR`, `MB_DATA_LEN`, `MB_DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS` | `2858fe1bb0a9` tr.1053-1054 |
| S7-1200 `MB_MASTER` | `REQ`, `MB_ADDR`, `MODE`, `DATA_ADDR`, `DATA_LEN`, `DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS`; cần `MB_COMM_LOAD` cấu hình cổng | `2858fe1bb0a9` tr.1070-1074 |
| FX5 Modbus serial | `SM8402` lỗi Modbus CH1, `SM8403` lỗi chốt CH1, `SD8402` mã, `SD8403` chi tiết; CH2 tương ứng SM8422/SM8423, SD8422/SD8423 | `59d55abddfe3` tr.865 |

`MB_CLIENT` cho DONE/ERROR chỉ đúng một scan. STATUS hợp lệ trong scan ERROR, và REQ giữ TRUE có thể phát giao dịch tiếp khi xong, nên tầng driver phải điều khiển REQ và tránh phát lại ngoài ý muốn (`2858fe1bb0a9` tr.1054). `MB_MASTER` phải tiếp tục được gọi với EN bật đến DONE hoặc ERROR, và REQ giữ TRUE có thể khởi tạo giao dịch mới sau khi xong (`2858fe1bb0a9` tr.1073). Khác biệt thời gian hoàn tất và tín hiệu của FX3U ADPRW, FX5 ADPRW hoặc FB Modbus/TCP còn **cần kiểm** trên bản hướng dẫn lệnh và cấu hình phần cứng cụ thể trước khi dùng. Không suy diễn ENO là DONE hoặc tự xóa cờ lỗi hãng nếu manual chưa xác nhận.

## Minh họa nối chuẩn hóa

```st
(* Pseudocode của wrapper S7-1200, MB_MASTER/MB_CLIENT gọi riêng mỗi scan *)
DrvDone := NativeDone;
DrvError := NativeError;
IF NativeError THEN
    CASE NativeStatusWord OF
        W#16#80C8: ErrClass := 10;
        W#16#80E1, W#16#80E2: ErrClass := 11;
        W#16#8180, W#16#8186, W#16#8189,
        W#16#818B, W#16#818C: ErrClass := 20;
        ELSE ErrClass := -1;
    END_CASE;
END_IF;
(* Tiếp tục giải mã exception 01..04 theo đường STATUS của FB được chọn. *)
(* Khóa request mới khi ErrClass = 20, cho đến khi xử lý cấu hình. *)
```

```text
FX3U LAD minh họa kết nối
  Điều kiện request + kiểm soát cổng -> ADPRW EN,s,s1,s2,s3,s4
  Cờ/mã hoàn tất thực tế (cần kiểm theo cấu hình) -> wrapper Done/Error/ErrClass
  Wrapper -> chẩn đoán theo ảnh scan mới nhất

FX5 LAD minh họa kết nối
  ADPRW hoặc FB Modbus/TCP (cần kiểm chân FB) -> wrapper
  Với serial, kiểm SD8402/SD8403 sau khi có sự kiện lỗi phù hợp
  730AH -> lấy byte thấp của chi tiết làm exception code
```

Không có manual Modbus CODESYS trong kho. Tên FB, chân, kiểu STATUS, cơ chế Done/Error và map lỗi CODESYS đều **chưa có nguồn trong kho**, cần kiểm khi tích hợp. Tất cả đoạn minh họa dùng cho học tập, không thể thay bước build/test thực tế trên CPU.
