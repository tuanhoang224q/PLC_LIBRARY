# Nối tầng ứng dụng với Modbus slave/server

## Hợp đồng chuyển dữ liệu

SCADA ghi các holding register vào ảnh input PLC trước scan ứng dụng. PLC cập nhật output/holding register phản hồi sau scan. Driver chỉ phục vụ một giao dịch cập nhật ảnh tại một thời điểm, giữ ổn định dữ liệu trong scan. Ở hai mẫu slave không có DrvReq/DrvDone vì server phản hồi theo phiên giao dịch của master. Giả định mỗi thông điệp ghi hoàn tất được chụp một lần, dữ liệu ghi được duy trì đến khi thông điệp mới tới. Mất kết nối hoặc timeout không tự tạo CmdSeq hay Heartbeat mới. Phần giao tiếp thực tế cần bảo đảm ghi CmdCode trước CmdSeq và nhất quán khi hai thanh ghi thuộc hai PDU khác nhau.

## S7-1200 Modbus TCP MB_SERVER

`MB_SERVER` được gọi mỗi chu kỳ, kết nối có instance DB, connection ID, port riêng. `HR_Start_Offset` xác định độ lệch dải HR trong vùng dữ liệu. Bảng holding register trong DB phải có địa chỉ truy cập trực tiếp phù hợp. Ví dụ biểu diễn ý tưởng, cần kiểm lại cú pháp và kiểu chân trên phiên bản TIA đích.

```st
// DB_HR: CmdCode, CmdSeq, Heartbeat, AckSeq, CmdResult hoặc SpRequest, SpApplied, StatusWord.
// Mỗi scan: sao chụp DB_HR ghi từ mạng vào input logic rồi ghi output về DB_HR.
MB_SERVER_instance(/* CONNECT, MB_HOLD_REG, ... cấu hình theo phiên bản TIA */);
```

Nguồn `2858fe1bb0a9` tr.997 (gọi chu kỳ và kết nối riêng), tr.1061-1063 (instance DB, HR_Start_Offset, Connected, Success_Count). Chân `MB_HOLD_REG` và chữ ký cụ thể cần kiểm với phiên bản lệnh đang dùng.

## S7-1200 Modbus RTU MB_SLAVE

`MB_COMM_LOAD` khởi tạo cổng truyền thông, `MB_SLAVE` được gọi định kỳ theo timeout master. Đệm DATA_PTR/địa chỉ truy cập phải map với dữ liệu ứng dụng. Ví dụ mạng LAD dạng mô tả.

```text
Network khởi động: MB_COMM_LOAD (tham số cổng kiểm theo thiết bị)
Network mỗi scan: MB_SLAVE (vùng DATA_PTR / holding-register theo cấu hình)
Network ứng dụng: xử lý ảnh CmdSeq hoặc SpRequest
```

Nguồn `2858fe1bb0a9` tr.1070 (cấu hình cổng/timeout), tr.1075 (DATA_PTR), tr.1080 (gọi MB_SLAVE định kỳ), tr.1083 (mã trạng thái). Hình dạng chân thực tế cần kiểm.

## S7-200 SMART MBUS_SLAVE

Khởi tạo `MBUS_INIT` cho cổng đã chọn rồi gọi một `MBUS_SLAVE` ở mỗi scan. Tạo vùng V cho HR, ví dụ bảng tr.500 ánh xạ VW200 với 40001. Cần kiểm cấu hình vùng đệm và chân thực tế trước khi triển khai.

```text
Khởi động: MBUS_INIT (port và vùng V)
Mỗi scan: MBUS_SLAVE
Copy word V từ vùng HR vào input ứng dụng và ghi output phản hồi.
```

Nguồn `e01b21f7169d` tr.494 (MBUS_INIT, tài nguyên cổng), tr.500 (HR và VW), tr.503 (một MBUS_SLAVE gọi mỗi scan).

## Mitsubishi FX5 slave RTU/TCP

Khởi tạo slave và ánh xạ MODBUS device trong cấu hình truyền thông FX5, đưa HR đến D, copy các D vào/ra tầng ứng dụng. Đọc vùng dữ liệu và chức năng ghi nhiều holding register từ `59d55abddfe3` tr.540, 550 và tr.920-921. Địa chỉ D, tham số cấu hình slave và đồng bộ giao dịch cần kiểm trong GX Works3. `ADPRW` là lệnh truy vấn phía master, không dùng làm động cơ xử lý yêu cầu đến ở slave.

```text
FX5 HR mapped D: D[n] -> CmdCode hoặc SpRequest
FX5 HR mapped D: D[n+1] -> CmdSeq nếu là mẫu handshake
PLC scan -> vùng D phản hồi AckSeq / CmdResult hoặc SpApplied / StatusWord
```

## FX3U và CODESYS

FX3U `ADPRW` qua `FX3U-485ADP-MB` là ngữ cảnh master, không phải thực hiện slave/server ở hai mẫu này. Chưa có nguồn đủ kiểm chứng slave FX3U trong kho, nên **cần kiểm** cấu hình hỗ trợ của thiết bị đích. Với CODESYS, **chưa có nguồn trong kho** về Modbus, cần kiểm tên FB, chân và cơ chế giữ dữ liệu trong thư viện giao tiếp tương ứng. ST sinh ra biểu diễn tầng ứng dụng, không tự triển khai giao thức.

## Exception và trạng thái ứng dụng

`CmdResult=1/2` và `SpReject` là kết quả **ứng dụng** trả về qua HR, không phải Modbus exception. Exception 01/02/03 thuộc protocol và do driver/server xử lý. Nguồn `f80d0d7132fd` tr.47-48. Timeout master cần được chuyển thành heartbeat hoặc tín hiệu giám sát ở ứng dụng, không suy diễn từ exception.
