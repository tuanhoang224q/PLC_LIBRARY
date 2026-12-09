# Nối driver Modbus TCP cyclic với PLC hãng

| Nền tảng | Chân/cơ chế đã kiểm nguồn | Nguồn |
|---|---|---|
| S7-1200 `MB_CLIENT` | `REQ`, `DISCONNECT`, `CONNECT_ID`, `IP_OCTET_1..4`, `IP_PORT`, `MB_MODE`, `MB_DATA_ADDR`, `MB_DATA_LEN`, `MB_DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS`; DONE/ERROR đúng 1 scan | `2858fe1bb0a9` tr.1053–1055 |
| S7-1200 | `MB_MODE=0`, `MB_DATA_ADDR=40001..49999`, 1..125 word cho FC03; `Connected` trong instance DB; `STATUS=16#80C8` timeout | `2858fe1bb0a9` tr.1055–1058 |
| FX5 `M+FX5UCPU-EN_ModbusTcp_ClientRead` | `i_bEN`, `i_bEnableRead`, `i_bBitOrWord=OFF` (word), `i_uModbusAddress`, `i_uAccessPoints` 1..125, `o_bOK`, `o_bReadComplete`, `o_bErr`, `o_uErrId`, `o_uReadData` | `475b34cc120d` tr.71–73 |
| FX5 | Bật `i_bEN` mở và tắt đóng, tắt sau hoàn thành/lỗi để xóa cờ, FB tự không phục hồi lỗi, `100H` vượt giới hạn point, `101H` kết nối sai chế độ | `475b34cc120d` tr.73–76 |
| FX3U | ADPRW qua FX3U-485ADP-MB là hướng chuyển sang Modbus RTU, **cần kiểm** chân và thông số trước khi dùng | `2276624772d5` tr.726–729 (chưa đối chiếu đủ ở mẫu này) |
| CODESYS | Chưa có nguồn trong kho về FB/tham số Modbus | Chưa có nguồn trong kho |

Minh họa SCL cho adapter S7-1200, cần tạo DB instance, buffer không optimized và cấu hình IP/ID/port theo công trình. Các tín hiệu ánh xạ là biến trung gian đã khai báo trong dự án.

```scl
"MB_CLIENT_DB"(REQ := DrvReq, DISCONNECT := DisconnectReq,
  CONNECT_ID := ConnectionId, IP_OCTET_1 := Ip1, IP_OCTET_2 := Ip2,
  IP_OCTET_3 := Ip3, IP_OCTET_4 := Ip4, IP_PORT := 502,
  MB_MODE := 0, MB_DATA_ADDR := 40001, MB_DATA_LEN := 1,
  MB_DATA_PTR := ReadBuffer, DONE => DrvDone, BUSY => DrvBusy,
  ERROR => DrvError, STATUS => StatusWord);
```

`ConnReq` ở tầng IR thể hiện mong muốn duy trì liên kết. Trên MB_CLIENT, `DISCONNECT=FALSE` cho phép kết nối khi yêu cầu, còn `DISCONNECT=TRUE` ưu tiên đóng (`2858fe1bb0a9` tr.1053–1054). `Connected` có thể lấy từ static `Connected` (`2858fe1bb0a9` tr.1057), cần kiểm phạm vi truy cập instance trên phiên bản TIA. Driver nên chụp `STATUS` tại Error sang `DrvErrCode` theo quy ước mã phù hợp kiểu INT của IR; STATUS là WORD nên có thể cần ánh xạ signed/unsigned. Với FX5, `o_bReadComplete` và `o_bErr` phải chuyển thành xung một scan và chu kỳ tắt `i_bEN` phải được tổ chức sao cho không gây đóng kết nối không mong muốn. Cần kiểm adapter thực tế.

`065d71170475` tr.10–12 khuyến nghị giữ kết nối TCP giữa các transaction. Phần mô phỏng cố ý chỉ có một transaction tại một thời điểm.
