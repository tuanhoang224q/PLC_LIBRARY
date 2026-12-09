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

## analog_v1 — bảng ánh xạ bổ sung S36

Mọi trang FX dưới đây là số trang PDF 1-based từ marker `<!-- page: N -->` của `10_processed/text/02_MITSUBISHI/42ccf0ec3a21.md`, không phải số trang in (thường lệch 2). Các câu/đồ thị bị thiếu ở bản Markdown của trang 489 và 520 đã được đối chiếu text PDF gốc.

| IR / chức năng | ST CODESYS | FX3U mnemonic liên tục | Trang PDF 42ccf0ec3a21 |
|---|---|---|---|
| move INT / DINT | dst := src | MOV / DMOV | 251–253 |
| move REAL | dst := src | DEMOV | 492 |
| ADD / SUB INT | toán hạng nâng LINT, tính +/−, LINT_TO_INT | ADD / SUB | 273–276 |
| ADD / SUB DINT | toán hạng nâng LINT, tính +/−, LINT_TO_DINT | DADD / DSUB | 273–276 |
| MUL INT / DINT | nâng LINT, nhân, thu hẹp về kiểu đích | MUL / DMUL vào 2/4 word tạm rồi MOV/DMOV phần thấp | 277–279; MOV 251–253 |
| DIV INT / DINT | nâng LINT, chia cắt về 0, thu hẹp | DIV / DDIV vào 2/4 word tạm rồi MOV/DMOV thương | 280–282; MOV 251–253 |
| math REAL | +, −, *, / với REAL | DEADD / DESUB / DEMUL / DEDIV | 507 / 508 / 509 / 510 |
| INT_TO_REAL / DINT_TO_REAL | cùng tên hàm | FLT / DFLT | 338–339 |
| REAL_TO_INT | DINT_TO_INT(TRUNC(src)) | INT | 519–520 |
| REAL_TO_DINT | TRUNC(src) | DINT | 519–520 |
| INT_TO_DINT | INT_TO_DINT(src) | MUL src K1 tmp; DMOV tmp dst (mở rộng dấu chính xác) | 277; 251–253 |
| compare INT / DINT | >, >=, <, <=, =, <> | LD>/LD>=/LD</LD<=/LD=/LD<>; dạng LDD tương ứng | 656–657 |
| compare REAL | >, >=, <, <= | DECMP src1 src2 Mtmp rồi đọc bit kết quả | 489 |
| limit INT / DINT | LIMIT(MN, IN, MX) | LIMIT/DLIMIT **MN MX IN OUT** | 663–665 |
| literal REAL | REAL#1.0 | DEMOV E1.0 vào cặp D tạm | 160; 492 |
| RUN và cold initialization | initialValue trong VAR | M8000 / M8002 | 827; 867 |
| ghép điều kiện/EN | IF cond THEN ...; END_IF | LD/LDI, AND/ANI, OR/ORI, ANB/ORB, OUT bit tạm | 185–193; 201–204 |

### Quyết định số học và địa chỉ

MUL 16 bit trả 32 bit; DMUL trả 64 bit. DIV 16 bit trả thương ở Dn, dư ở Dn+1; DDIV trả thương ở cặp Dn/Dn+1, dư ở Dn+2/Dn+3. Không xuất trực tiếp các lệnh này vào out của IR. Vùng tạm đủ 2/4 word rồi chép đúng 1/2 word về out, nên giữ hợp đồng wrap mà không phá biến bên cạnh. Mô hình IL kiểm cả vùng ghi rộng và dấu của dư; MIN/-1 được hạ thành nhánh MOV MIN vì manual trang 281 quy định native DIV overflow là lỗi.

EN được tính và lưu M7679 **trước** action, rồi dùng lại cho từng bước hạ lệnh; không tính lại condition sau khi đã ghi một phần đích. Scratch mỗi rung được cấp phát lại trong D7000–D7999 và M7000–M7677; M7678 dành nhánh DIV overflow, M7679 dành EN. Đọc hai nguồn trước khi ghi giúp alias src=dst vẫn đúng. Không có lệnh pulse P.

Không dùng LDD để so sánh bit-pattern REAL như số nguyên. DECMP được chạy dưới M8000 ngay trước rung tiêu thụ, tránh giữ kết quả từ scan trước: base Mtmp báo S1>S2, Mtmp+1 báo bằng, Mtmp+2 báo S1<S2 (trang 489). GE/LE OR thêm bit bằng. Mỗi compare có ba bit riêng trong rung, hỗ trợ cả series/parallel. Literal REAL được DEMOV E... vào D tạm; không giả định ECMP hay mọi lệnh float chấp nhận E trực tiếp. Literal integer nguồn FLT/DFLT cũng được nạp D trước vì operand của chúng là register.

ST phép nguyên nâng nguồn lên LINT rồi thu hẹp rõ ràng, tránh phụ thuộc kích thước trung gian native CPU khi wrap 16/32 bit. Kết quả REAL được mô hình lượng tử float32 sau từng phép. Lỗi chia 0, REAL ngoài miền normal hữu hạn, conversion ngoài miền và LIMIT đảo biên làm mô hình dừng với thông báo; không âm thầm sinh đáp án giả. Mẫu phải chặn các trường hợp đó. Validator kiểm kiểu, không chứng minh tính đúng của EN.

### REAL sang nguyên: cắt, không làm tròn

Trang 519 có sơ đồ INT và DINT ghi “The decimal part is cut.” Trang 520 có một bullet dùng từ “rounded” không nhất quán; bảng flag M8021 trên chính trang 520 nói phần thập phân bị cắt, còn M8022 mô tả ngoài miền thì không phản ánh kết quả. Chọn **truncate toward zero**, kiểm -3.75 → -3 và +3.75 → 3. Không dùng wrap để che overflow của conversion. Miền input bảo thủ INT −32768..32767 và DINT −2147483583..2147483583 lấy từ bảng trang 520; phải kiểm tra lại giới hạn trên CPU trước khi dùng sát biên.

[CODESYS TRUNC](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_trunc.html) trả DINT, cắt phần lẻ về 0; do đó REAL_TO_INT trong IR được xuất `DINT_TO_INT(TRUNC(x))`, REAL_TO_DINT xuất `TRUNC(x)`. Không chọn [CODESYS REAL_TO_INT](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_real_to.html), vì phép đó làm tròn. Đã đọc hai trang chính thức ngày 2026-12-09. Đây là CODESYS V3: V2.3 TRUNC trả INT, không nằm trong profile này.

### PLCopen XML và Siemens

XML khai báo INT/DINT/REAL bằng kiểu cơ sở, initialValue theo declaration; block MOVE, ADD/SUB/MUL/DIV, INT_TO_REAL/DINT_TO_REAL/INT_TO_DINT, LIMIT có input EN, output ENO/OUT, inVariable cho toán hạng và outVariable cho đích. REAL→nguyên dùng block TRUNC rồi DINT_TO_INT khi cần, cùng quy tắc ST. executionOrderId tăng theo thứ tự thực thi cả compare lẫn action. Core XML không thay byte. TC6 XSD kiểm cấu trúc, không xác nhận overload, kích thước trung gian, EN giữ đích hay ngoại lệ MIN/-1 của một runtime; khi nhập vào IDE phải đối chiếu hợp đồng và bổ sung logic tương đương ST nếu block native có semantics khác.

Compare GT/GE/LT/LE/EQ/NE chạy không EN rồi ghép bằng block AND với đường Boolean vào, tránh giữ TRUE cũ khi nhánh bị ngắt. Math nguyên dùng block INT_TO_LINT/DINT_TO_LINT trước phép tính rồi LINT_TO_INT/LINT_TO_DINT sau phép tính, như ST.

Siemens xuất mô tả network với CMP, MOVE, ADD/SUB/MUL/DIV, LIMIT, CONVERT/TRUNC, EN và thứ tự rung. S7-1200 dùng NORM_X/SCALE_X là cách chuẩn để xử lý analog; nguồn `2858fe1bb0a9`, trang PDF 92, 268–269. Không sao chép dải module hay địa chỉ FX vào Siemens. Mọi export vẫn chỉ software_checked.

Vùng thiết bị FX3U đã đối chiếu trang 90–95 và 133–134: M thường kết thúc ở M7679; không dùng M7680–M7999. D7000–D7999 phải để làm data register thông thường, không cấp phát file register. Analog khởi tạo BOOL writable bằng RST và numeric writable bằng MOV/DMOV/DEMOV dưới M8002, nên vùng latch không mang trạng thái cũ vào cold-start; warm restart không thuộc profile.
