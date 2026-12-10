# Nối driver Modbus RTU với lệnh PLC thực

Mẫu dùng driver trừu tượng `DrvReq/DrvBusy/DrvDone/DrvError/DrvErrCode/RegHi/RegLo`. Một request phải đọc **hai holding register FC03 liên tiếp**, nhận đồng thời hai word rồi phát Done đúng một scan. Giữ trạng thái khi đang chạy, không phát request chồng. Mỗi hãng cần bộ điều hợp chuyển tín hiệu kết thúc thực tế thành xung một scan, map giá trị lỗi và thực hiện watchdog/timeout. Địa chỉ register, baud, parity, station và cách diễn giải word do manual **model đồng hồ** quyết định; chưa có nguồn xác nhận model cụ thể.

## FX3U qua FX3U-485ADP-MB

Tham khảo `2276624772d5`, tr.726–729 (ADPRW FX3U), và mẫu `33e7897fdc8f`, tr.28–29 (hình ADPRW, cờ execution/completion ở ví dụ Mitsubishi). Cần kiểm chính xác chân, thời điểm giữ cờ và cấu hình module trên CPU/module dùng thật. Minh họa LAD ở mức ý tưởng, không phải một chương trình import được:

```text
DrvReq cạnh lên -> ADPRW station, H03, start_register, K2, D_buffer, M_status
Status đang thực hiện -> DrvBusy
Status hoàn tất bình thường -> chụp D_buffer[0..1] -> RegHi/RegLo -> DrvDone (1 scan)
Status lỗi -> DrvErrCode -> DrvError (1 scan)
```

| Tham số / tín hiệu | Chức năng | Nguồn |
|---|---|---|
| station / function / address / count | Trạm, FC03, địa chỉ đầu, hai word | `2276624772d5` tr.726–729; `33e7897fdc8f` tr.28 |
| read destination / completion flag | Buffer và cờ hoàn tất ADPRW | `33e7897fdc8f` tr.28–29 |
| Busy, Done, Error | Suy ra từ cờ thực thi/hoàn tất, tạo xung một scan tại adapter | `33e7897fdc8f` tr.28–29; cần kiểm chi tiết trạng thái phiên bản CPU |

Sơ đồ mẫu Mitsubishi ở tr.28 chứa xử lý cờ hoàn tất riêng, khác với `DrvDone` một scan. Adapter chụp hai word và tự đưa Done xuống FALSE scan sau. Thời gian/chính xác ánh xạ trạng thái FX3U cần kiểm trước vận hành.

## FX5 RTU và Modbus/TCP

`31932c6bc71b` tr.1113–1115 xác nhận `ADPRW` có hai dạng (6 và 8 toán hạng), không dùng lẫn trên một master. Với dạng tám toán hạng `ADPRW_8(EN,s1,s2,s3,s4,s5,n,d1,d2)`, bảng trang 1115:

| Chân | Ánh xạ | Nguồn |
|---|---|---|
| `s1`, `s2` | Slave station, FC03 | `31932c6bc71b` tr.1115 |
| `s3`, `s4` | Địa chỉ Modbus và số access points bằng 2 | `31932c6bc71b` tr.1115 |
| `s5`, `d1` | Vùng dữ liệu ghi và vùng nhận đọc | `31932c6bc71b` tr.1115 |
| `d2`, `n` | Ba bit trạng thái liên tiếp và kênh | `31932c6bc71b` tr.1114–1115 |

```text
ADPRW_8(EN:=ReadTrigger, s1:=Station, s2:=H03, s3:=StartAddress,
        s4:=K2, s5:=WriteBuffer, n:=Channel,
        d1:=ReadBuffer, d2:=StatusBits)
```

Trạng thái `d2` chiếm ba bit, nên phải cấp vùng riêng rồi chuyển sang Busy/Done/Error theo trạng thái hướng dẫn `59d55abddfe3` tr.553 (cần kiểm bảng cờ và phiên bản). Với TCP, `475b34cc120d` tr.71–76 mô tả FB `M+FX5UCPU-EN_ModbusTcp_ClientRead`, `i_bEN`, `i_bEnableRead`, `i_uModbusAddress`, `i_uAccessPoints`, `o_bReadComplete`, `o_bErr`, `o_uReadData`. Đây là phương án TCP khác giao diện vật lý RTU của mẫu. Theo tr.75, FB không tự phục hồi lỗi và yêu cầu logic đưa `i_bEN` xuống thấp để xóa trạng thái kết quả. Adapter phải chụp dữ liệu và tạo Done một scan.

## Siemens S7-1200 RTU

`2858fe1bb0a9` tr.1070: `MB_COMM_LOAD` cấu hình mỗi cổng RTU một lần, dùng `MB_DB` gắn với instance `MB_MASTER`. `MB_MASTER` và các chân ở tr.1072–1076:

| Chân | Ánh xạ | Nguồn |
|---|---|---|
| `REQ` | Xung yêu cầu (adapter) | `2858fe1bb0a9` tr.1072–1074 |
| `MB_ADDR` | Địa chỉ slave | `2858fe1bb0a9` tr.1072–1073 |
| `MODE`, `DATA_ADDR`, `DATA_LEN` | `0`, địa chỉ holding register kiểu 4xxxx, `2` | `2858fe1bb0a9` tr.1073–1075 |
| `DATA_PTR` | Vùng DB/M trực tiếp chứa 2 word | `2858fe1bb0a9` tr.1072–1075 |
| `DONE`, `BUSY`, `ERROR`, `STATUS` | Hoàn tất một scan, đang chạy, lỗi một scan, mã trạng thái | `2858fe1bb0a9` tr.1072–1074 |

```text
MB_COMM_LOAD(PORT:=ConfiguredPort, MB_DB:=MasterInstanceDB, ...); // cấu hình lúc khởi động
MB_MASTER(REQ:=ReadTrigger, MB_ADDR:=Station, MODE:=0,
          DATA_ADDR:=HoldingAddress4xxxx, DATA_LEN:=2,
          DATA_PTR:=ReadBuffer, DONE=>DoneRaw, BUSY=>BusyRaw,
          ERROR=>ErrorRaw, STATUS=>StatusRaw);
```

Đây là ST phác thảo, cần chọn đúng biến PORT, instance DB và kiểu con trỏ trên TIA. Theo `2858fe1bb0a9` tr.1070 và 1073, `DONE` và `ERROR` chỉ TRUE một scan; STATUS có hiệu lực khi ERROR. Gọi FB tiếp tục từng scan khi Busy, giữ một instance cho một cổng, đảm bảo buffer được chụp trong scan Done. Không tự dùng `STATUS` như mã INT nếu chưa định nghĩa phép chuyển WORD.

## CODESYS

**Chưa có nguồn trong kho** cho manual FB Modbus của CODESYS. Chưa xác định tên FB, tham số, trạng thái hoặc thư viện. Tích hợp sau khi có manual/version thực tế. `program.st` chỉ mô tả **logic tầng ứng dụng** và dùng tín hiệu driver do adapter cấp.

## Nguyên tắc dữ liệu

`f80d0d7132fd` tr.5–7, 11, 15–16 xác nhận một holding register 16 bit và byte cao trước byte thấp trong PDU. Big-endian này không xác định thứ tự **hai register** của một DINT. Tầng adapter trả `RegHi` và `RegLo` theo thứ tự nhận trên dây; `WordSwap` do người dùng thiết lập theo tài liệu thiết bị. DINT có dấu và giả định không rollback là quy tắc ứng dụng, không do Modbus áp đặt.
