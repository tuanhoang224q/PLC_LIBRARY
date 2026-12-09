# Ghi chú triển khai theo hãng – machine_state_lite

Ví dụ dùng bảy bit trạng thái one-hot và `StateCode` INT cho HMI. Những input `StartReady`/`StopDone` cần kết nối với phản hồi thật của tầng trình tự. Khi tích hợp phải giữ ưu tiên `Abort`/`StopOK`, timeout, dừng, rồi các lệnh khác, cùng thứ tự network từ trên xuống.

## Mitsubishi FX3U

- X/Y là relay I/O, M là relay phụ trợ; vùng M latch và thường có thể tùy tham số CPU (`42ccf0ec3a21`, tr.90, 95). Dùng M0–M23 cho bit cạnh/đích chuyển và T0/T1 cho watchdog; Timer T có các cơ sở thời gian khác nhau theo số hiệu (`42ccf0ec3a21`, tr.100). Cần xác nhận 3000/4000 ms khi nạp project thực.
- Các mạng tiếp điểm NO/NC, nối series/parallel có lệnh `LD`, `LDI`, `AND`, `ANI`, `OR`, `ORI` và nhóm lệnh ghép nhánh (`42ccf0ec3a21`, tr.185–193). `SET`/`RST` cho bit trạng thái (`42ccf0ec3a21`, tr.216–218). Giữ rung Reset rồi Set theo thứ tự IR để không phá one-hot trong scan chuyển.
- Có thể tái thiết kế máy trạng thái bằng step relay S và step ladder `STL`/`RET`, có hướng dẫn khởi tạo bước và chuyển bước (`42ccf0ec3a21`, tr.75, 764, 788). Mẫu hiện dùng bit M one-hot để giữ tương đương ST/IL và tránh lệ thuộc khối STL trong nguồn IR.
- Khi cần một xung khởi động đặc thù CPU, manual có M8002 trong nhóm monitor và initial pulse (`42ccf0ec3a21`, tr.867). Mẫu tính `Stopped` từ complement của sáu bit còn lại để xác định cold start. Khi chuyển sang latch hoặc restart kiểu warm cần thiết kế và thử lại chính sách khởi tạo.

## Mitsubishi FX5

FX5 có `SET`/`RST` và mô tả tác động khi cùng đích bị set/reset trong scan (`31932c6bc71b`, tr.45). FX5 cũng hỗ trợ step ladder và bước SFC ở chương lệnh tương ứng (`31932c6bc71b`, tr.95, 961–962). Giữ thứ tự các network sinh từ IR, kiểm lại ưu tiên giữa `ToAborted`, `ToStopped`, timeout và phản hồi. Ánh xạ địa chỉ M/T/Y cho một model FX5 cụ thể: **chưa có nguồn trong kho** đủ cho cấu hình sa bàn này.

## Siemens S7-1200

Đặt các bit trạng thái và nhớ cạnh trong DB với thuộc tính nonretentive. S7-1200 cho phép cấu hình retain cho memory M/DB (`2858fe1bb0a9`, tr.81–82). Tài liệu mô tả network `S`/`R` và chốt `RS`/`SR` có tính ưu tiên khác nhau (`2858fe1bb0a9`, tr.196–197). Có thể triển khai riêng network theo thứ tự IR hoặc dùng CASE SCL có hành vi tương đương, sau đó kiểm lại one-hot, StateCode và RunEnable trên target. Việc ánh xạ địa chỉ I/O, time base timer và HMI cho CPU thực tế: **chưa có nguồn trong kho** xác nhận project cụ thể.

## CODESYS / IEC 61131-3

IEC 61131-3 mô tả `SR` và `RS` với hai mức ưu tiên chốt và TON tiêu chuẩn (`63b123cc9026`, tr.38, 40). Lập trình theo sáu bit latch và `Stopped` suy ra, hoặc bằng enum/CASE khi viết tay, cần giữ cùng hợp đồng chuyển trạng thái. File `program.plcopen.xml` chỉ là sản phẩm xuất để import vào hệ IEC. Phiên bản CODESYS, thiết lập retain và I/O mapping thực tế: **chưa có nguồn trong kho** để xác nhận, phải build và kiểm nghiệm riêng.

## Veichi VC

Tài liệu Veichi VC mô tả bit M và step relay S, cùng trường hợp lập trình với STL (`8d9225e42bea`, tr.51, 85). Có thể chọn bảy bit trạng thái hoặc xây dựng lại bằng step S, nhưng phải so sánh trình tự và timeout với IR. Lệnh, số hiệu timer, chính sách latch và mapping cụ thể của model VC đích: **chưa có nguồn trong kho**.

## Về PackML

Các tên `Stopped`, `Idle`, `Starting`, `Execute`, `Stopping`, `Aborted`, `Held` được dùng để diễn giải một máy trạng thái rút gọn. **PackML chỉ là tham khảo khái niệm; chưa có nguồn trong kho** cho chuẩn PackML. Không gắn nhãn đạt chuẩn PackML. Mẫu không thay thế quy trình an toàn máy hay E-Stop phần cứng.
