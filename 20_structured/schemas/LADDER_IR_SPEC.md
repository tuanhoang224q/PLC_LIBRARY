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
