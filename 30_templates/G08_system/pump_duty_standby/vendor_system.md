# Hướng dẫn ghép hệ thống bơm cho các hãng

Tệp này được viết tay cho `pump_duty_standby`. Cần giữ ngữ nghĩa thực thi **theo scan**, các khóa lỗi chỉ xóa sau cạnh lên Reset hợp lệ, và thời gian giãn khởi động chung sau *mọi* cạnh lên lệnh chạy. Đầu ra `program.fx3u.il`, `program.st`, `program.plcopen.xml` và `siemens_lad.md` được exporter sinh tự động từ `program.ladder.json`; phần dưới là hướng dẫn ghép vào project thiết bị thực.

## Mitsubishi FX3U

- Gắn `X000`–`X011` và `Y000`–`Y005` theo bảng I/O trong README. Nhóm X/Y dùng địa chỉ cơ số tám. Dải relay phụ M và timer T được trình bày trong bảng thiết bị FX3U, nguồn **doc_id `42ccf0ec3a21`, trang PDF 90–95**.
- Bản mẫu dùng `M0`–`M19` cho bit trạng thái. Bảng relay phụ cho phép cấu hình vùng có giữ giá trị bằng tham số PLC, vì vậy cần kiểm tra thiết lập **không lưu** của các M này để giữ hợp đồng `cold_nonretentive`. Nguồn **`42ccf0ec3a21`, trang 90 và 95–96**. Đây là điều kiện triển khai cần xác nhận trong project thật.
- `T0`, `T1` theo dõi feedback 3.000 ms; `T2` theo dõi thời gian giãn 5.000 ms. Bảng timer cho `T0`–`T191` theo cơ sở 100 ms. Nguồn **`42ccf0ec3a21`, trang 90 và 100–103**. Duy trì thứ tự rung và khoảng một scan `StaggerGap` để timer tắt đầu vào trước một lần bắt đầu tiếp theo.
- Phần tử tiếp điểm, nhánh điều kiện và coil được mô tả trong **`42ccf0ec3a21`, trang 185–193, 201–204**. Chạy đúng từng rung để `FaultN` khóa lệnh ngay, và giữ Reset/Set theo thứ tự của IR.
- Có thể thay bộ bit luân phiên Auto bằng **`ALTP`** trong chương trình FX3U thuần khi đã tạo được một xung chính xác trên cạnh lên yêu cầu hợp lệ. `ALT` kiểu thực thi liên tục đảo giá trị mỗi chu kỳ chạy nếu đầu vào giữ ON, còn `ALTP` là kiểu xung. Phải giữ quy tắc bỏ qua phiên Pref/Stop không hợp lệ và không thay đổi logic failover/giãn khởi động. Nguồn **`42ccf0ec3a21`, trang 413–414 (FNC 66 ALT/ALTP)**.

## Mitsubishi FX5

- Khi chuyển sang GX Works3/FX5, hãy đặt tên tag tương ứng `DemandRun`, `Lock1`, `ActiveDuty2`, `Pump1Cmd` ... rồi tái tạo mạng điều kiện từ IR. Tài liệu FX5 liệt kê các lệnh `OUT`, `OUT T`, `SET` và `RST` trong bảng lệnh đầu ra, nguồn **doc_id `31932c6bc71b`, trang PDF 55–56**.
- Địa chỉ vật lý, vùng giữ dữ liệu và đặc tính timer của CPU FX5 đang dùng phải được đối chiếu lại theo project cụ thể. Chưa có nguồn trong kho xác nhận một phép ánh xạ địa chỉ FX3U sang từng model FX5 cụ thể; không dùng nguyên xi `M0`–`M19` và `T0`–`T2` khi chưa kiểm tra thiết bị đích.

## Siemens S7-1200

- Tạo các PLC tag BOOL tương ứng với I/O và bit trạng thái, triển khai chu trình trong một FB/OB được gọi tuần hoàn. Bảng vùng process image, vùng M và bộ nhớ chương trình của S7-1200 nằm ở **doc_id `2858fe1bb0a9`, trang PDF 25–28, 81–95**. Gắn địa chỉ I/Q dựa trên CPU/module và cấu hình TIA Portal thực tế.
- Các bit `PrevDemand`, `PrevReset`, `PrevPump1Cmd`, `PrevPump2Cmd` phải giữ giá trị giữa **các scan**, còn chính sách cold start của mẫu yêu cầu khởi tạo chúng về FALSE. Manual S7-1200 cho phép cấu hình vùng M, FB và DB có giữ giá trị; nguồn **`2858fe1bb0a9`, trang 82**. Cần chọn cấu hình phù hợp và kiểm tra startup trong project.
- Dùng ba instance timer on-delay cho giám sát feedback và giãn khởi động, bảo toàn thứ tự đọc `Q` sau khi gọi instance. Mô tả khái niệm TON `IN`, `PT`, `Q` và đồ thị thời gian nằm trong **doc_id `63b123cc9026`, trang PDF 40–41**. Cú pháp tên thư viện timer cụ thể của từng phiên bản TIA Portal cần kiểm tra trên IDE, **chưa có nguồn trong kho** xác nhận chính xác mã gọi đã import cho CPU đích.

## CODESYS / IEC 61131-3

- Sử dụng ST ở `program.st` như đầu vào tham khảo hoặc triển khai các network LD tương ứng. Mỗi instance TON phải được gọi một lần trên mỗi scan. Chuẩn IEC nêu khối TON và sơ đồ quan hệ `IN`, `PT`, `Q` ở **doc_id `63b123cc9026`, trang PDF 40–41**.
- Đặt các bit tự giữ lỗi và nhớ cạnh trong vùng biến có vòng đời phù hợp, đồng thời cấu hình cold start không lưu theo hợp đồng IR. Địa chỉ I/O, mặc định lưu sau mất điện và mapping timer cụ thể của một CODESYS runtime đang triển khai **chưa có nguồn trong kho**; bắt buộc xác nhận qua cấu hình target.

## Veichi VC (tham khảo khi tự port)

- Bảng thiết bị VC liệt kê relay phụ `M`, timer `T` và địa chỉ X/Y theo cơ số tám, với phạm vi thay đổi tùy dòng CPU. Nguồn **doc_id `8d9225e42bea`, trang PDF 49–51**. Do đó cần lập bảng mapping mới và kiểm tra cấu hình vùng được lưu sau mất nguồn, nguồn **`8d9225e42bea`, trang 28–31, 51**.
- Tài liệu có hướng dẫn `ALT` (alternate output) cho một số dòng VC, cụ thể bảng tại **`8d9225e42bea`, trang 197**. Chỉ dùng sau khi xác minh dòng CPU hỗ trợ và đã bảo đảm mỗi chu kỳ hợp lệ chỉ phát một xung đảo. Với VC1 hoặc cấu hình khác, **chưa có nguồn trong kho** xác nhận phép thay thế đồng nhất cho logic Auto này.
- Chưa có kết quả chuyển đổi/kiểm thử trực tiếp từ IR sang IDE VC trong kho mẫu này; cần hiện thực và kiểm tra lại thời gian, thứ tự lệnh và liên động công suất.

## Nghiệm thu khi đưa lên thiết bị

Khi tích hợp thực, kiểm tra chiều tác động và tín hiệu `FaultN`/`RunningN` theo bản vẽ điện, nạp các tham số 3 giây và 5 giây phù hợp thời gian khởi động thực, đo khoảng cách giữa cạnh chạy P1/P2, thử Stop/Fault/Reset trên sa bàn, rồi đánh giá mạch bảo vệ an toàn độc lập. Các số trang ở trên là số trong dấu `<!-- page: N -->` của văn bản nguồn trong kho.
