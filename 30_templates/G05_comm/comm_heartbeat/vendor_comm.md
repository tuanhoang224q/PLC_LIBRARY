# Nối driver heartbeat với hãng

| Nền tảng | Chân/cơ chế | Nguồn |
|---|---|---|
| S7-1200 `MB_CLIENT` | `REQ`, `DISCONNECT`, `MB_MODE`, `MB_DATA_ADDR`, `MB_DATA_LEN`, `MB_DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS` | `2858fe1bb0a9` tr.1053–1055 |
| S7-1200 | FC06 ghi một holding register `MB_MODE=1`, FC03 đọc holding register `MB_MODE=0`, độ dài 1; buffer non-optimized DB hoặc M | `2858fe1bb0a9` tr.1055–1056 |
| FX5 client đọc | `i_bEN`, `i_bEnableRead`, `i_bBitOrWord=OFF`, `i_uModbusAddress`, `i_uAccessPoints`, `o_bReadComplete`, `o_uReadData`, `o_bErr` | `475b34cc120d` tr.71–73 |
| FX5 | `i_bEN` bật mở, tắt đóng, các cờ hoàn tất/lỗi được xóa khi tắt EN; cần logic khôi phục lỗi riêng | `475b34cc120d` tr.73–75 |
| FX3U | ADPRW/FX3U-485ADP-MB phục vụ định hướng RTU, chân chi tiết **cần kiểm** | `2276624772d5` tr.726–729 (chưa đối chiếu đủ) |
| CODESYS | Chưa có nguồn trong kho về FB/tham số Modbus | Chưa có nguồn trong kho |

Adapter S7-1200 gọi MB_CLIENT tuần tự cho hai bước, ghi `TxHeartbeat` theo FC06 và đọc `PeerHb` bằng FC03. Sau bước đọc thành công mới phát xung `DrvDone` một scan. Nếu bất kỳ bước nào lỗi/timeout, phát `DrvError` một scan. Ví dụ SCL rút gọn cho bước đọc (các tham số IP và instance cần khai báo tại dự án):

```scl
"MB_CLIENT_Read_DB"(REQ := ReadPulse, DISCONNECT := NOT Enable,
  CONNECT_ID := ReadConnId, IP_OCTET_1 := Ip1, IP_OCTET_2 := Ip2,
  IP_OCTET_3 := Ip3, IP_OCTET_4 := Ip4, IP_PORT := 502,
  MB_MODE := 0, MB_DATA_ADDR := 40002, MB_DATA_LEN := 1,
  MB_DATA_PTR := PeerBuffer, DONE => ReadDone,
  BUSY => ReadBusy, ERROR => ReadError, STATUS => ReadStatus);
```

Mẫu ví dụ phải bổ sung state machine ghi trước, đọc sau, latch dữ liệu và xử lý cạnh. `DONE`/`ERROR` MB_CLIENT dài một scan (`2858fe1bb0a9` tr.1054). FX5 cần FB ghi tương ứng, tên và chân **cần kiểm** trong tài liệu hãng trước tích hợp. `DrvReq` là xung chu kỳ ứng dụng, còn các request thực trên đường truyền được tuần tự hóa. `065d71170475` tr.10–12 đề xuất duy trì kết nối TCP và dùng một kết nối cho mỗi ứng dụng khi phù hợp.
