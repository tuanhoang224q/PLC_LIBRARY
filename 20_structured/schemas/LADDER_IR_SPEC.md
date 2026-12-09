# Ladder-IR 1.0 — hợp đồng thực thi

Phạm vi GĐ 4 là chuẩn biểu diễn và ba ví dụ đối chiếu. Đây chưa phải toàn bộ ngôn ngữ Ladder, bộ mẫu sản xuất GĐ 6 hoặc bộ kiểm thử GĐ 7.

## Cấu trúc

`program.ladder.json` tuân theo `ladder_ir.schema.json`. Chương trình gồm khai báo biến, rungs theo thứ tự, ánh xạ thiết bị, nguồn tài liệu và giả định. Mỗi rung có một action; nhiều action phải tách thành nhiều rung để thứ tự ghi rõ ràng.

| Thành phần | Ý nghĩa |
|---|---|
| contact, negated=false | NO logic: dẫn khi bit TRUE |
| contact, negated=true | NC logic: dẫn khi bit FALSE |
| series.children | Các nhánh nối tiếp, kết quả AND |
| parallel.children | Các nhánh song song, kết quả OR |
| coil normal | Ghi kết quả điều kiện cả khi TRUE và FALSE |
| coil set/reset | Khi điều kiện TRUE thì ghi TRUE/FALSE; khi FALSE giữ giá trị |
| ton | Hộp TON có instance, input và preset_ms |
| ctu | Hộp đếm cạnh lên có instance, count, reset và preset |

NO/NC là phép kiểm tra giá trị logic, không khẳng định loại tiếp điểm vật lý ngoài tủ điện. `StopOK` trong ví dụ được định nghĩa TRUE khi tín hiệu cho phép đang khoẻ.

## Scan và trạng thái

- Một task tuần hoàn, đọc ảnh input đầu scan, xử lý rung từ trên xuống. Giá trị ghi ở rung trước được thấy bởi rung sau trong cùng scan; ảnh output được đưa ra khi runtime cập nhật I/O.
- Mỗi instance FB chỉ gọi một lần trong mỗi scan và luôn được gọi, kể cả input FALSE. Không bọc lời gọi TON trong IF input: làm vậy có thể bỏ qua thao tác reset timer.
- Cold start không lưu: BOOL FALSE; TON ET=0/Q=FALSE; CTU CV=0/Q=FALSE/bộ nhớ cạnh FALSE. Khởi động ấm, vùng có lưu và nhiều task chưa nằm trong profile.
- Coil tự giữ đọc giá trị Run hiện tại trước khi ghi lại. Một biến không được có nhiều coil normal hoặc trộn normal với set/reset. Cặp set/reset được xử lý theo thứ tự rung: action được thực thi sau cùng thắng.
- Chỉ đọc `instance.Q` sau rung gọi instance. TON ET và CTU CV là trạng thái mô tả ở profile; schema 1.0 chưa cho dùng chúng làm toán hạng tiếp điểm.
- TON không lưu: input FALSE đặt ET=0/Q=FALSE; input TRUE liên tục đủ preset thì Q=TRUE. Thời điểm chính xác phụ thuộc tick và scan của runtime. Mô hình kiểm thử lấy quan sát TRUE đầu tiên làm mốc t=0.
- CTU profile: chỉ tăng một đơn vị ở cạnh FALSE→TRUE; bão hoà tại preset cố định; reset ưu tiên và đặt CV/Q về 0/FALSE. Bộ nhớ cạnh lấy giá trị count mỗi scan. Các profile khác phải khai báo riêng nếu có hành vi bão hoà hoặc reset khác.

## Kiểm tra bắt buộc

Schema kiểm tra cấu trúc, kiểu và trường bắt buộc. `ladder_ir.py` kiểm tra thêm tên/địa chỉ không trùng, tham chiếu hợp lệ, role của input/output, một lần gọi FB, thứ tự đọc Q, duplicate coil, depth của biểu thức, timer chia hết 100 ms và giới hạn preset. Alias `X0`/`X000` được coi là cùng địa chỉ.

Kiểm tra source doc_id tồn tại và trang trong phạm vi được thực hiện bởi `evaluate_ladder.py` cho ví dụ. Các lần trích tri thức GĐ 5 phải kiểm tra tương tự với registry; JSON Schema đơn thuần không xác minh được nội dung PDF.

Chưa hỗ trợ trong bản 1.0: tiếp điểm cạnh độc lập, arithmetic/compare, FB tùy ý, nhiều task, ngắt, nhảy, vòng lặp, vùng nhớ có lưu, nhiều người ghi biến, mảng hoặc cấu trúc. Công cụ phải từ chối phần chưa hỗ trợ, không tự thay thế bằng logic gần đúng.

## Phiên bản và nguồn

Thay đổi làm khác ngữ nghĩa phải tăng major version và cung cấp migration. Không đổi ý nghĩa của một trường đã lưu bằng cách sửa tài liệu hướng dẫn.

Nguồn nội bộ: Mitsubishi FX3 programming `doc_id=42ccf0ec3a21`, trang vật lý 96–109 (timer/counter), 185–193 (tiếp điểm/coil), 201–204 (ORB/ANB). IR là thiết kế nội bộ dựa trên các ngữ nghĩa này, không phải định dạng do Mitsubishi hay PLCopen công bố.

## Bổ sung 1.1 — profile analog_v1 (S36)

Đây là mở rộng **bổ sung**, không thay ngữ nghĩa core: tài liệu IR core_scan_v1 phiên bản 1.0 vẫn hợp lệ và exporter giữ nguyên byte. File analog dùng schema_version 1.1; schema phân nhánh theo profile và vẫn áp dụng toàn bộ ràng buộc 1.0 cho core. Vì không sửa ý nghĩa trường cũ, không cần tăng major hay migration 27 chương trình cũ. Không được dùng compare hoặc action số trong file core.

`analog_v1` kế thừa contact, series/parallel, coil normal/set/reset, TON/CTU và hợp đồng scan của core. Bổ sung INT/DINT/REAL, role input/output/internal, initial mặc định 0, retentive=false. BOOL vẫn initial FALSE; instance vẫn khởi tạo như core. Mỗi toán hạng số là tên biến hoặc object `{type,value}`; không ép kiểu ngầm. Numeric input là ảnh module analog, dải module do từng mẫu khai báo. Các trường hợp literal/initial không hữu hạn, integer không nguyên hoặc ngoài miền kiểu đều bị từ chối.

| Cấu trúc | Trường mới | Hợp đồng |
|---|---|---|
| compare | op="compare", operator, in1, in2 | GT/GE/LT/LE/EQ/NE, cùng kiểu; kết quả BOOL, dùng trong series/parallel |
| move | kind="move", condition, src, dst | src và dst cùng kiểu số |
| math | kind="math", condition, operator, in1, in2, out | ADD/SUB/MUL/DIV; ba toán hạng cùng kiểu |
| convert | kind="convert", condition, operator, src, dst | INT_TO_REAL, DINT_TO_REAL, REAL_TO_INT, REAL_TO_DINT, INT_TO_DINT |
| limit | kind="limit", condition, mn, in, mx, out | INT/DINT cùng kiểu; MN ≤ MX; min(MX,max(MN,IN)) |

REAL EQ/NE bị từ chối vì equality chính xác không ổn định sau lượng tử float32 và không biểu diễn dung sai kỹ thuật. Dùng hai so sánh theo dải. REAL LIMIT không có lệnh FX tương ứng trong phạm vi này; dựng bằng compare+move. TON.ET và CTU.CV không được dùng làm toán hạng.

`condition` là EN: FALSE không tính toán và không ghi đích; TRUE thực thi một lần mỗi scan, không dùng biến thể pulse. Nhiều numeric action ghi cùng biến được phép và theo thứ tự rung; sau cùng thắng. Đích được phép trùng nguồn. Cấm mọi ghi input. Quy tắc duplicate/mixed coil BOOL không thay đổi.

INT/DINT là two's-complement 16/32 bit: kết quả toán học giữ phần thấp, gồm MUL và DIV; thương cắt về 0. FX native DIV tại MIN/-1 báo overflow, nên exporter xử lý riêng bằng nhánh trả MIN để thực hiện hợp đồng wrap. Chia 0 là lỗi runtime mô hình (cả ST lẫn IL); validator không suy diễn để chứng minh divisor khác 0. Mẫu phải chặn bằng EN và ghi rõ trong README.

REAL là IEEE754 binary32, lượng tử tại input, literal, initial và mỗi phép. Phạm vi FX đã chọn chỉ gồm 0 và số normal hữu hạn; NaN/Inf, overflow, subnormal/underflow bị từ chối hoặc báo lỗi khi chạy mô hình (manual trang 158–160). REAL→nguyên cắt phần thập phân về 0, không dùng CODESYS REAL_TO_INT làm tròn. Chuyển ngoài dải đích không thuộc wrap: mẫu phải chặn và mô hình báo lỗi, với miền bảo thủ ghi trong ANALOG_V1_NOTES.

INT chiếm một D; DINT/REAL chiếm Dn và Dn+1, word thấp trước. Địa chỉ đầu chẵn được khuyến nghị, không bắt buộc. Validator kiểm toàn bộ word chiếm dụng, không chỉ địa chỉ đầu. Analog dành D7000–D7999/M7000–M7679 cho exporter; biến người dùng không được chồng lên chúng. Mỗi so sánh REAL giữ 3 bit M tạm trong rung (M7000–M7677), nên một rung chứa tối đa 226 so sánh REAL; validator từ chối khi vượt (S36). M8000 và M8002 là bit hệ thống dùng trong code sinh. Thứ tự, role, Q-read-before-call và giới hạn độ sâu vẫn được kiểm tra.

Các mô hình thực thi **văn bản đã xuất**, không dùng IR để tính đáp án thay exporter. IL dùng bộ nhớ word thật để thấy ghi tràn sang D kế tiếp; ST đọc declaration/biểu thức. `evaluate_templates.py` chạy scan analog qua `--group 00_conformance --only analog_scale_int analog_compare_alarm analog_real_math`; G01–G03 mặc định không đổi. Expected số nguyên chính xác; REAL có tolerance tuyệt đối, mặc định 1e-4, hoặc `{value,tol}`; đối chiếu ST/IL dùng relative tolerance 1e-6 với abs_tol=0. Invariant được diễn giải bằng AST whitelist, không eval Python. Ví dụ và giới hạn cho tác giả mẫu ở [ANALOG_V1_NOTES.md](ANALOG_V1_NOTES.md).
