# Quy tắc chuyển Ladder-IR 1.0

## ST — profile CODESYS Standard

Biến BOOL là symbolic local trong mẫu; cần ánh xạ I/O cho dự án thật. `series` → AND, `parallel` → OR và luôn đặt ngoặc; contact negated → NOT. Coil normal → phép gán; set/reset → IF condition THEN gán TRUE/FALSE. Gọi các FB theo thứ tự rung.

TON dùng IN/PT kiểu BOOL/TIME; preset_ms viết thành `T#2000ms`. CTU của CODESYS Standard dùng CU/RESET/PV, với PV kiểu WORD: `Count(CU := Pulse, RESET := Reset, PV := WORD#3)`. Không tự đổi RESET thành R nếu chưa chọn đúng profile thư viện. Q được đọc ở câu lệnh sau lời gọi.

Nguồn chính thức: [CODESYS TON](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Timer/TON.html), [CODESYS CTU](https://content.helpme-codesys.com/en/libs/Standard/3.5.22.0/Counter/CTU.html). Mẫu kiểm tra theo hợp đồng này, chưa được biên dịch bằng CODESYS trên máy.

## Mitsubishi FX3U — mnemonic IL

| IR | Đầu rung/nhánh | Nối tiếp | Song song |
|---|---|---|---|
| NO contact | LD device | AND device | OR device |
| NC contact | LDI device | ANI device | ORI device |
| Biểu thức con | LD/LDI mở khối | ANB kết khối | ORB kết khối |

Không có lệnh `ANDI` trong profile FX3: tiếp điểm NC nối tiếp là `ANI`. Mỗi biểu thức con được hoàn tất rồi mới ghép ANB/ORB. Bộ xuất giới hạn độ sâu để nằm trong tập con đã hỗ trợ; trường hợp vượt giới hạn bị từ chối. Một action mỗi rung giúp không cần dùng MPS/MRD/MPP để chia nhiều output.

- Coil normal/set/reset → OUT/SET/RST. Kết thúc chương trình bằng END.
- TON chỉ ánh xạ tới T0–T191 cơ sở 100 ms của FX3U. OUT Tn K(preset_ms/100); không làm tròn và không thay timer có lưu. Ví dụ 2 giây → OUT T0 K20.
- CTU chỉ ánh xạ C0–C99 16-bit không lưu theo cấu hình giả định. Đếm bằng OUT Cn Kpreset; sau đó đánh giá reset và RST Cn; tiếp điểm Cn được đọc sau cả hai để reset thắng trong cùng scan. Preset từ 1 đến 32767, cố định trong mẫu.
- X/Y là địa chỉ bát phân; M/T/C là thập phân. Schema không chứng minh module I/O tương ứng đã lắp trên CPU. Không chuyển ánh xạ này nguyên xi sang FX5/Q.
- File `.fx3u.il` là danh sách mnemonic không chứa số bước. Mở dự án đúng CPU FX3U trong GX Works, dùng chế độ nhập list/mnemonic được phiên bản IDE hỗ trợ; nhập opcode/operand rồi convert/rebuild và kiểm tra Ladder. Không khẳng định đuôi `.il` là định dạng import trực tiếp của mọi phiên bản GX Works. Bộ chuyển CSV/project theo IDE thuộc công việc tích hợp sau.

Nguồn nội bộ `42ccf0ec3a21`, trang vật lý 96–109, 185–193, 201–204; [manual chính thức Mitsubishi](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d16601/jy997d16601r.pdf).

## PLCopen XML LD — TC6 2.01

Namespace `http://www.plcopen.org/xml/tc6_0201`. Mỗi POU có interface/localVars, body/LD và khai báo các instance TON/CTU kiểu derived. Mỗi phần tử đồ thị có localId duy nhất, position và các connectionPoint. `connection.refLocalId` trỏ về phần tử cấp tín hiệu, không trỏ xuôi về đầu nhận.

- contact → variable; negated xác định NO/NC.
- series nối output phần tử trước vào input phần tử sau.
- parallel dùng chung đầu vào; danh sách đầu ra các nhánh đi vào điểm nối tiếp theo (hợp OR).
- coil dùng storage none/set/reset, nối sang rightPowerRail.
- TON/CTU → block có typeName và instanceName; chân IN/CU/RESET nhận mạng Boolean, PT/PV nhận inVariable với literal có kiểu. Q được tham chiếu qua tên instance.Q ở rung sau. Không thêm EN có thể làm mất lời gọi khi input FALSE.
- Giữ executionOrderId của coil/block theo rung. Tọa độ chỉ phục vụ bố trí cơ bản; chưa tối ưu sơ đồ đồ họa.

XSD được dùng: `00_raw/17_PLCOPEN/_unzipped/document_6c0ac59e0542/tc6_xml_v201.xsd`. Ba XML mẫu phải vượt XSD và kiểm tra localId/refLocalId. Schema-valid chưa bảo đảm IDE import/compile thành công: cần chọn thư viện Standard, nối task và map I/O trong CODESYS rồi build. Thư viện chưa có bước tự động đó.

Tham khảo định dạng: [PLCopen XML Exchange](https://www.plcopen.org/standards/xml-echange/).

## Siemens LAD — mô tả network

Mỗi rung thành network theo đúng thứ tự. Contact NO/NC và nhánh nối tiếp/song song giữ nguyên phép Boolean; coil normal là assignment, set/reset phải ghi rõ ưu tiên. Dùng tag I/Q/M hoặc biến DB được cấu hình cho đúng CPU, không dùng địa chỉ FX.

TON và CTU cần instance riêng. Dùng PT kiểu TIME; CTU chân reset thường là R, phải kiểm tra declaration thực tế theo CPU/thư viện. Nếu bộ đếm đích tiếp tục tăng CV sau PV, giới hạn CU bằng CV<PV để giữ quy tắc bão hoà của IR; kiểm tra cạnh khi reset và khi đổi preset. Các file `siemens_lad.md` là hướng dẫn dựng network, không phải TIA Portal XML import.

## Phạm vi xác nhận

Đã kiểm tra schema, quan hệ đồ thị XML, sinh file lặp lại ổn định, bảng chân trị start-stop và chuỗi scan trong hai mô hình con ST/IL. Các mô hình không thay thế compiler, simulator của hãng hoặc PLC thật. Timer được thử ở bước 100 ms lý tưởng; reset khi CU giữ TRUE qua lúc nhả reset vẫn cần kiểm tra trên CPU FX đích. Ba ví dụ yêu cầu Pulse trở về FALSE trước cạnh đếm tiếp sau reset.
