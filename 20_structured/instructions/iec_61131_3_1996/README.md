# Gói S07 — hàm và khối cơ bản IEC 61131-3

51 bản ghi `source_checked`, trích từ tài liệu Common Elements (bản trích 1996), doc_id `63b123cc9026`. Đây là gói đầu của GĐ 5.1, chưa phải hoàn tất IEC/CODESYS/PLCopen.

| Nhóm | Số bản ghi |
|---|---:|
| Hàm một biến số | 11 |
| Số học và gán MOVE | 7 |
| Dịch/xoay và logic bit | 8 |
| Chọn và so sánh | 10 |
| Chuỗi ký tự | 9 |
| Chuyển kiểu | 2 |
| SR/RS/R_TRIG/F_TRIG | 4 |

Mỗi JSON có kiểu đầu vào/đầu ra, ngữ nghĩa, điều kiện dùng, giới hạn, nguồn trang, ví dụ ST và sơ đồ hộp LD ký hiệu. Nhãn ANY_* là nhóm kiểu, không bảo đảm mọi overload có trên mọi hãng. Các điều kiện miền toán học và khuyến nghị tránh ngoài dải là ràng buộc kỹ thuật bổ sung; không coi chúng là mô tả chính sách lỗi của mọi runtime.

LD trong gói này là mô tả minh hoạ, không phải Ladder-IR 1.0 có thể xuất. Ladder-IR hiện chỉ hỗ trợ một tập con nhỏ hơn; không đưa các hộp mới vào exporter trước khi bổ sung schema và kiểm thử. Ví dụ ST chưa được compile. Các bản ghi không mang trạng thái target_tested.

Kiểm tra: 51 JSON hợp schema; ID/chữ ký không trùng; doc_id và số trang hợp lệ; hash PDF khớp registry. Chọn ngẫu nhiên 6/51 mục với seed 20261207 (DIV, CONCAT, SIN, XOR, SUB, SEL), đối chiếu ảnh PDF trang 26–29; kiểm tra thêm TRUNC, SR, RS, R_TRIG, F_TRIG tại trang 25, 38–39. Chi tiết ở tracking/s07_review_sample.json và knowledge_validation_iec_61131_3_1996.json.

Các khác biệt phải giữ rõ:

- Nguồn ghi TRUNC có đầu ra ANY_INT; [CODESYS hiện hành](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_operator_trunc.html) mô tả đầu ra DINT. Không đổi chữ ký IEC thành chữ ký CODESYS mà không ghi profile.
- F_TRIG trong nguồn có trạng thái M được lưu; Q ở lần gọi đầu phụ thuộc giá trị M và CLK, không mặc định luôn FALSE.
- Bảng CTU ở trang 39 dùng PVmax; đây là việc cần làm ở gói tiếp theo. Không đồng nhất với CTU bão hoà tại preset của profile minh hoạ GĐ 4.
- Mẫu chỉ dùng chỉ số chuỗi hợp lệ, ASCII, số dịch trong độ rộng và toán học trong miền xác định; không suy diễn hành vi tràn/chia 0/ngoài dải.

Gói tiếp theo: NE, các chuyển kiểu/overload thời gian còn lại, CTU/CTD/CTUD/TP/TON/TOF; sau đó các khối PLCopen Motion và đối chiếu CODESYS. Tài liệu Common Elements vẫn INDEXED vì mới được trích một phần.
