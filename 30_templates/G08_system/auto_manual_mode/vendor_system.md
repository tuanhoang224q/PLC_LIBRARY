# Ghi chú tích hợp hãng – auto_manual_mode

Ba nút xung tương ứng X003/X004/X005; các bit cạnh `Prev*` cập nhật ở cuối scan. Đầu ra motor phải nối qua liên động điện, mạch an toàn, contactor hoặc drive thực tế theo thiết kế sa bàn. Bảng địa chỉ trong README là cấu hình ví dụ của exporter.

## Mitsubishi FX3U

- X/Y là relay input/output, M là relay phụ trợ nội bộ. FX3U có vùng M thông thường và vùng M latch, cách chia có thể được đổi bằng tham số CPU. Ví dụ dùng M0–M20 cho trạng thái scan không giữ điện và T0 để canh thời gian (`42ccf0ec3a21`, tr.90, 95, 100). Khi nạp CPU phải xác nhận tham số retentive tương ứng, tránh bất ngờ khôi phục chế độ cũ.
- LAD/IL thực hiện NO/NC với `LD`/`LDI`, ghép chuỗi/nhánh với `AND`/`ANI`, `OR`/`ORI` và lệnh nhóm tương ứng (`42ccf0ec3a21`, tr.185–193). Các chốt chu kỳ và trạng thái dùng `SET`/`RST` (`42ccf0ec3a21`, tr.216–218). Cần giữ thứ tự mạng từ trên xuống của IR để ưu tiên Off/Reset và xử lý timeout cùng scan.
- FX3U có lập trình step ladder với relay S và lệnh `STL`/`RET` (`42ccf0ec3a21`, tr.75, 764). Với đúng mẫu ba chế độ này, nên giữ ba bit one-hot và các bit đích như bản IR để giữ hành vi kiểm thử. Khi chuyển sang STL, phải thiết kế lại logic chuyển bước và kiểm tính tương đương trước khi xuất bản.
- Lệnh timer `T` có nhiều cơ sở thời gian theo số hiệu, phải hiệu chỉnh preset 5000 ms theo timer đã chọn (`42ccf0ec3a21`, tr.100). Không dùng bit M8000/M8002 cho init vì mẫu đặt trạng thái Off bằng logic tổ hợp ở cuối mỗi scan; thông tin monitor và initial pulse thuộc `42ccf0ec3a21`, tr.867.

## Mitsubishi FX5

FX5 có lệnh `SET`/`RST`; khi cùng đích xuất hiện nhiều lần trong một scan cần đối chiếu thứ tự tác động thực tế để giữ ưu tiên an toàn của mẫu (`31932c6bc71b`, tr.45). Tài liệu FX5 cũng có chương lệnh SFC/step ladder (`31932c6bc71b`, tr.95, 961–962). Khi port, ánh xạ lại các tag I/O, M, timer theo CPU và dự án FX5 cụ thể: **chưa có nguồn trong kho** xác nhận một ánh xạ trực tiếp toàn bộ X/Y/M/T FX3U sang mẫu cấu hình FX5 này.

## Siemens S7-1200

Khuyến nghị khai báo các bit mode, chờ dừng và cạnh nút bằng tag BOOL trong DB không giữ trạng thái. S7-1200 cho phép cấu hình retentive cho M và DB, cần tắt retain cho các bit của mẫu để đáp ứng cold start (`2858fe1bb0a9`, tr.81–82). LAD có các lệnh `S`/`R`, `RS`/`SR` với quy tắc trội set/reset khác nhau (`2858fe1bb0a9`, tr.196–197); dùng các network theo thứ tự IR hoặc biểu thức SCL tương đương và kiểm lại Off ưu tiên. Ánh xạ X/Y/T của FX3U sang địa chỉ/tag S7-1200 thực tế phụ thuộc cấu hình phần cứng, **chưa có nguồn trong kho** cho bản gán của sa bàn.

## CODESYS / IEC 61131-3

IEC 61131-3 mô tả các khối hai trạng thái `SR`/`RS` và TON (`63b123cc9026`, tr.38, 40). Với dự án CODESYS, giữ các tag BOOL nonretentive và timer riêng, rồi ánh xạ các input/output theo thiết bị. Đây là gợi ý triển khai theo IEC; thông tin về địa chỉ I/O, thứ tự runtime và cấu hình retain của **một phiên bản CODESYS cụ thể**: **chưa có nguồn trong kho**. File `program.plcopen.xml` là sản phẩm exporter, cần import, build và kiểm online trên runtime đích.

## Veichi VC

Tài liệu Veichi VC mô tả relay phụ trợ M và trạng thái S có thể dùng với STL (`8d9225e42bea`, tr.51, 85). Có thể ghép lại mạng one-hot bằng relay nội bộ và khóa chéo, sau đó kiểm phép đo scan trên PLC thực. Địa chỉ thực, timer và tính duy trì của project VC đang dùng: **chưa có nguồn trong kho** xác nhận, cần đối chiếu model trước khi nạp.

## Ranh giới tích hợp

`CycleDone`, `AllHome`, `Motor1AutoReq`, `Motor2AutoReq` là hợp đồng giao tiếp với tầng điều khiển tuần tự và cảm biến thực. Timeout 5000 ms, debounce nút, thời gian dừng drive và phản hồi cơ cấu phải được xác minh cho phần cứng cụ thể. E-Stop và chức năng an toàn phải được triển khai độc lập với logic sa bàn.
