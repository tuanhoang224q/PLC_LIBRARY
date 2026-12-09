# vfd_control_word_builder - GĐ 6.6 - S39 luồng B - analog_v1 - software_checked

## Dùng cho

Sa bàn dựng control word từ các lệnh RUN, dừng coast, quick stop, enable, acknowledge và chiều quay. Đây là **word quy ước mô phỏng**. Các trọng số được đặt thành literal trong JSON để thay theo cấu hình adapter đã kiểm chứng. Không nạp trực tiếp `CtrlWord` này vào VFD thật.

## Biến và ánh xạ FX3U

`program.ladder.json` → `bindings.mitsubishi_fx3u` là danh sách đầy đủ địa chỉ. `Enable`, `StopOK`, `CommOK`, `DrvFault`, `RunReq`, `Off2Req`, `Off3Req`, `ResetReq`, `RevReq` là BOOL input X, `Always` là input TRUE cố định của sa bàn. `FreqCmd`, `FreqMax` là INT input D, đơn vị 0,01 Hz. `DrvRun`, `DrvRev`, `FaultReset` là BOOL output Y. `FreqRef`, `CtrlWord` là INT output D. Các biến `PrevRun`, `PrevReset`, `RunLatched`, `Permissive`, `StartEdge`, `AckEdge`, `Off2OK`, `Off3OK`, `OnBit`, `EnableBit`, `DirBit` là M nội bộ. Sáu biến `WOn`, `WOff2`, `WOff3`, `WEnable`, `WAck`, `WDir` là D nội bộ.

## Giao diện biến tần trừu tượng

Adapter nhận `DrvRun`, `DrvRev`, `FreqRef`, `FaultReset`; cập nhật `DrvFault`, `CommOK` đầu **mỗi scan 100 ms**. `DrvRun`/`DrvRev` là mức, `FreqRef` là INT 0,01 Hz, `FaultReset` là **xung một scan** trên cạnh lên `ResetReq` khi `RunReq=FALSE`, `DrvRun=FALSE` và cho phép điều khiển. Adapter chuyển các mức thành chân native hoặc giao dịch truyền thông tuần hoàn. Không có Req/Done/Error giao dịch ở tầng ứng dụng này. Adapter tự theo dõi timeout, phản hồi và chuyển lỗi thành `CommOK=FALSE` / `DrvFault=TRUE` trước scan. Không dùng tín hiệu status cũ như trạng thái mới sau mất liên lạc.

| Trọng số minh họa | Ý nghĩa của mức 1 | Căn cứ |
|---|---|---|
| 1 | `OnBit = DrvRun` | Chân RUN S7-1200, `2858fe1bb0a9` tr.923; **vị trí bit chưa xác nhận** |
| 2 | `Off2OK = Enable ∧ StopOK ∧ CommOK ∧ ¬Off2Req` | OFF2 active-low ở S7-1200, `2858fe1bb0a9` tr.923; **vị trí bit chưa xác nhận** |
| 4 | `Off3OK = Enable ∧ StopOK ∧ CommOK ∧ ¬Off3Req` | OFF3 active-low ở S7-1200, `2858fe1bb0a9` tr.923; **vị trí bit chưa xác nhận** |
| 8 | `EnableBit = Permissive` | Chân điều kiện chạy của mô phỏng; **bit native cần manual VFD** |
| 16 | `FaultReset` xung | F_ACK ở S7-1200 `2858fe1bb0a9` tr.923 và S7-200 `e01b21f7169d` tr.581; **vị trí bit chưa xác nhận** |
| 32 | `DirBit = DrvRev` | Chân DIR, `2858fe1bb0a9` tr.924–925; **vị trí bit chưa xác nhận** |

Trong ví dụ, `RevReq=TRUE` chọn chiều ngược. Chân DIR Siemens có tương tác với dấu `SPEED_SP`, cần adapter xác lập dấu và mức DIR nhất quán theo `2858fe1bb0a9` tr.925. Không diễn giải trọng số trên là mapping USS/PROFIdrive tiêu chuẩn.

## Logic theo rung

Rung đầu tạo `Permissive`, cạnh lên `RunReq`, sau đó reset `RunLatched` khi bất kỳ điều kiện dừng nào xuất hiện và chỉ set khi có **cạnh start mới**. `DirectionChanged` phát hiện `RevReq` đổi khi đang có `DrvRun` và reset latch ngay trong scan. `DrvRun` chỉ TRUE khi latch và permissive cùng TRUE. `DrvRev` chỉ theo chiều khi đang chạy. Muốn chạy chiều mới phải bỏ `RunReq`, chờ dừng theo phản hồi tốc độ trong sequencer/adapter, rồi cấp cạnh start. Rung Ack tạo xung một scan khi không có bất kỳ yêu cầu chạy nào. Các rung LIMIT kẹp `FreqMax` vào [0, 5000] (mức trần 50 Hz minh họa cho sa bàn), sau đó kẹp `FreqCmd` trong [0, min(FreqMax, 5000)]. Khi dừng đặt `FreqRef=0`. Sáu nhánh trọng số và các ADD tạo `CtrlWord` trong cùng scan. Cuối scan cập nhật `PrevRun`, `PrevReset` và `PrevRev`.

## An toàn, giả định và giới hạn

Stop, mất `CommOK`, mất `StopOK`, `DrvFault`, Off2 và Off3 thắng RUN. `StopOK=TRUE` khi khỏe. Sau phục hồi phải nhả rồi nhấn lại RunReq. `FaultReset` không chạy cùng lệnh Run. Khi `RevReq` đổi lúc `DrvRun` đang TRUE, rung khóa chiều bỏ lệnh chạy và giữ OFF đến cạnh RunReq mới. Để bảo đảm đảo chiều **chỉ sau khi dừng hẳn**, sequencer/adapter phải chờ TON hoặc `FreqOut≈0` trước khi cho phép start lại. Mẫu word-builder chưa có phản hồi `FreqOut`, nên không thể tự xác nhận motor đã dừng. Trạng thái `CtrlWord` không chứng minh VFD đã nhận lệnh. `Always=TRUE` là hằng logic từ lớp tích hợp. Giới hạn 5000 tương ứng 50,00 Hz chỉ là giả định sa bàn, cần chọn theo motor/biến tần. E-stop/STO xử lý phần cứng độc lập.

## Ánh xạ sang hãng thật

`vendor_drive.md` nêu chân và lệnh Mitsubishi FR, Siemens USS, Veichi VC MODRW và Inovance Easy320. Tất cả bit control word và quy đổi tần số phải kiểm trong manual của đúng VFD. PLC FX3U/FX5 có họ IVCK/IVDR/IVRD/IVWR, không đồng nghĩa ghi `CtrlWord` quy ước trên vào thiết bị.

## File và sinh lại

`program.ladder.json` là nguồn chuẩn, `testcases.json` chứa chuỗi scan. Các file `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` chỉ sinh bằng:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_control_word_builder/program.ladder.json --out 30_templates/G06_drive/vfd_control_word_builder
```

## Kiểm thử

Test bao phủ start/dừng/restart có chủ ý, fault, mất/phục hồi truyền thông, OFF2/OFF3, Ack xung, Enable, biên tần số và invariants ở từng scan. `software_checked` chỉ xác nhận logic mô hình, ST/IL và XSD. Chưa build IDE hay kiểm bằng VFD thật.
