# Mitsubishi FX3U | Bản đồ thiết bị và đối chiếu FX5U

Gói 1 của Giai đoạn 5.3 ghi 32 vùng thiết bị FX3U trong `mitsubishi_fx3u_devices.json`. Mỗi vùng có địa chỉ đầu, địa chỉ cuối, cơ số, độ rộng, quyền truy cập và khả năng giữ dữ liệu khi mất nguồn.

## Khác biệt khi chuyển sang FX5U

| Thiết bị FX3U | Khi chuyển sang FX5U |
| --- | --- |
| `T0–T191` | `OUT T` dùng bước 100 ms. |
| `T192–T199` | Timer 100 ms cho chương trình con/ngắt. Bật Routine Timer trong CPU Parameter của FX5U và đặt địa chỉ bắt đầu 192 nếu giữ dải này. |
| `T200–T245` | Dùng `OUTH T` để giữ bước 10 ms. |
| `T246–T249` | Dùng `OUTHS ST0–ST3` cho timer tích lũy 1 ms. Đổi cả tham chiếu tiếp điểm, giá trị hiện tại và lệnh reset tương ứng. |
| `T250–T255` | Dùng `OUT ST4–ST9` cho timer tích lũy 100 ms. Đối chiếu cấu hình latch của vùng ST nếu cần giữ sau mất nguồn. |
| `T256–T511` | Dùng `OUTHS T` để giữ bước 1 ms. |
| `C200–C234` | Tra ánh xạ tham chiếu sang `LC0–LC34`. Rà chiều đếm, preset âm, loại lệnh và hành vi ngõ ra trước khi chọn cách thay thế. |
| `C235–C255` | Chế độ FX3-compatible dùng `LC35–LC55`. Xác nhận tham số, phân công ngõ vào và lệnh trước khi chốt ánh xạ. |
| `M8000–M8511`, `D8000–D8511` | Tra theo từng chức năng trong bảng thiết bị đặc biệt SM/SD. |
| Vùng latch của `M/S/C/D` | Đối chiếu cấu hình FX5U với latch mặc định, latch có thể đổi và latch cố định của FX3U. Kiểm tra riêng dữ liệu cần giữ qua mất nguồn. |

Ví dụ tính thời gian đặt. Trên FX3U, `OUT T200 K123` có thời gian đặt **1,23 giây**. Trên FX5U, `OUTH T200 K123` giữ giá trị đó. Nếu lập trình `OUT T200 K123` trên FX5U, thời gian đặt là **12,3 giây**.

Địa chỉ `X` và `Y` dùng hệ bát phân. Trong JSON, `end: 247` với `radix: 8` biểu diễn hậu tố `367`. Với thanh ghi `D` ghép 32 bit, địa chỉ nhỏ hơn chứa word thấp.

## Nguồn và xác minh

- FX3U, JY997D16601-R, trang PDF 90–91 cho dải địa chỉ, 100–102 cho timer, 105 và 119–121 cho bộ đếm. [FX3 Programming Manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d16601/jy997d16601r.pdf#page=90)
- FX5U, JY997D55401-AH, trang PDF 63–65 cho timer/counter, 130 cho latch và 298–299 cho bộ đếm tương thích. Ánh xạ khi chuyển đổi theo bảng thiết bị của Mitsubishi. [Mitsubishi Transition Handbook](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/jy997d66201/jy997d66201p.pdf#page=108)
- 32/32 vùng đã đối chiếu biên địa chỉ. 4/32 mẫu ngẫu nhiên được đối chiếu ảnh PDF. Báo cáo nằm ở `tracking/s15_memory_map_validation.json`. Bảng chưa được kiểm tra bằng GX Works2/GX Works3 hoặc PLC thật.
