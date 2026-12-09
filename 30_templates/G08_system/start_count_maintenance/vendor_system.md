# Ghi chú tích hợp hãng – start_count_maintenance

Adapter phải đọc và ghi snapshot `TotalStarts`, `StartsSinceService`, `WindowStarts` cùng dấu hợp lệ. Sau cold start, cấp snapshot đã kiểm tra vào ba đầu vào `Restore*` và phát `RestoreReq` trong scan đầu. Khi `RestoreWindowStarts>0`, chương trình cố ý chạy lại nguyên một cửa sổ để giữ giới hạn số lần khởi động.

## Mitsubishi FX3U

- Theo manual `42ccf0ec3a21`, trang PDF **90–91**, D0–D199 là vùng general có thể cấu hình latch, D200–D511 là vùng latch mặc định có thể đổi cấu hình, D512–D7999 là vùng latch cố định. Chọn vùng lưu snapshot riêng không chồng D0–D14 và D7000–D7999 dành cho exporter. Vùng giữ bằng pin phụ thuộc tình trạng pin; lưu ý đường khởi tạo dữ liệu trong chương trình (`42ccf0ec3a21`, trang PDF **45–46**).
- Timer thường T0/T1 có đơn vị cơ sở 100 ms, preset K trong 1–32767. Mỗi nửa 1800000 ms dùng preset `K18000`; phép cộng DINT dùng dạng double-word (`42ccf0ec3a21`, trang PDF **100–101**, **251–253**, **273–276**). Cờ scan khởi động `M8002` được mô tả tại trang PDF **867**.
- Cần mapping các đầu vào số trong thanh ghi từ adapter/HMI, kiểm tra word cao thấp cho DINT và ưu tiên bảo vệ dừng thực tế trước `StartPermit` (`42ccf0ec3a21`, trang PDF **90–91**). Phải lưu snapshot ngoài các D output đang được Ladder-IR khởi tạo trong cold start.

## Mitsubishi FX5 / FX5U

- FX5U cho phép cấu hình vùng latch M500–M7679 và D200–D7999 qua CPU Parameter/Latch Range (`6ea6d6739f2f`, trang PDF **129–131**). Tạo một vùng snapshot riêng, xác minh chế độ lưu của CPU và không tái dùng địa chỉ scratch FX3U.
- Nhóm lệnh timer và cách gọi `OUT T` được trình bày trong `31932c6bc71b`, trang PDF **138–139**. Khi chuyển sang FX5 cần kiểm lại đơn vị thời gian và cách reset mỗi TON theo scan của đích, bảo đảm hai pha cộng thành khoảng một giờ.

## Siemens S7-1200

- Dùng DB chứa snapshot và đặt thuộc tính `Retain` cho từng tag trong optimized global DB; standard DB có cơ chế áp dụng thuộc tính Retain chung theo khối. Tùy loại instance DB, có lựa chọn `Retain`, `Non-retain` và `Set in IDB` (`2858fe1bb0a9`, trang PDF **82**).
- Warm restart giữ vùng retentive và khởi tạo lại vùng không giữ. Memory reset có thể xóa vùng retentive (`2858fe1bb0a9`, trang PDF **62–64**). Xây dựng hai instance TON trong network LAD, rồi nạp snapshot vào các cổng restore trong bước khởi tạo.

## CODESYS / IEC 61131-3

- IEC 61131-3 có khai báo `VAR RETAIN` cho biến cần giữ và nêu ví dụ biến giữ khi khởi động (`63b123cc9026`, trang PDF **15–17**, **20**). Adapter trên target hỗ trợ có thể đặt ba số đếm và cờ hợp lệ tại `VAR RETAIN`, sau đó nạp vào input restore.
- `VAR PERSISTENT` của CODESYS, cách phát hiện cold/warm restart của từng runtime và chu kỳ ghi dữ liệu cụ thể: **chưa có nguồn trong kho**. Phải kiểm tra tài liệu runtime trước khi triển khai.

## Veichi VC1/VC1S

- `Saving Range` trong System Block định nghĩa vùng M/S/C/D giữ lại. Khi mất nguồn, bản sao vùng chọn có thể được lưu vào EEPROM và được kiểm tra để khôi phục lúc mở nguồn (`8d9225e42bea`, trang PDF **28–31**). Đặt vùng D cho snapshot, giới hạn dải theo model và kiểm lại cách ghép từ DINT theo mô tả vùng nhớ (`8d9225e42bea`, trang PDF **53**).

## Checkpoint và tuổi thọ bộ nhớ

Các nguồn kể trên chưa đưa ra số chu kỳ ghi EEPROM/flash cụ thể dùng được cho thiết kế này, do đó **chưa có nguồn trong kho** cho định mức tuổi thọ ghi. Adapter nên có dấu hợp lệ, đối chiếu tính nhất quán và chính sách checkpoint phù hợp để tránh ghi flash mỗi scan. Không thể khôi phục chính xác pha hai TON trong profile `cold_nonretentive`; cửa sổ mới kéo đủ giờ sau restore được ưu tiên bảo thủ.
