# Ánh xạ dự án lưới chắn rác theo PLC

Giữ tên tag và thứ tự rung trong IR. Bảng địa chỉ đề xuất trong README. Mỗi timer/counter gọi một lần mỗi scan, kể cả khi IN/CU FALSE, đọc Q sau lời gọi. Reset counter ưu tiên, CV bão hòa tại PV theo profile. Lệnh động cơ điều khiển mạch contactor với phản hồi độc lập.

## Siemens S7-1200

- Dùng I0.0-I1.3, Q0.0-Q0.6 và M0.0-M2.4 theo README. Kiểm tra trùng địa chỉ, vùng M không retentive và vùng system/clock memory. 2858fe1bb0a9, trang PDF 81-91.
- Bảy IEC TON instance riêng với PT tương ứng 5, 20, 30, 3, 10, 5, 30 s. Hai CTU instance PV=2 và PV=4, chân R reset. 2858fe1bb0a9, trang PDF 201-211. Nếu CV tiếp tục tăng sau PV, cần kiểm tra cách bảo đảm bão hòa theo IR và cạnh khi reset. Dựng network theo siemens_lad.md, kiểm tra trên CPU mục tiêu.
- Hẹn giờ thực tế đặt IntervalTimer PT=T#30m sau khi xác minh cách lập lịch. PT 30 s dùng cho sa bàn. Cấu hình DB instance không lưu.

## Mitsubishi FX3U

- Dùng X000-X013, Y000-Y006, M0-M20, T0-T6, C0-C1 theo README. X/Y cơ số tám; timer và counter cơ số mười. Kiểm tra vùng không lưu. 42ccf0ec3a21, trang PDF 90-109.
- Timer T0-T6 cơ số 100 ms, OUT T với K50, K200, K300, K30, K100, K50, K300; hẹn giờ thực tế 30 phút dùng K18000. Counter OUT C0 K2 và OUT C1 K4, RST Cn sau OUT để reset ưu tiên. 42ccf0ec3a21, trang PDF 96-109.
- LD/LDI, AND/ANI, OR/ORI, ANB/ORB và OUT theo 42ccf0ec3a21, trang PDF 185-204. program.fx3u.il là danh sách mnemonic tham khảo cho GX Works, chưa xác minh định dạng import.

## Mitsubishi FX5U

- Port theo tag và thứ tự rung trong GX Works3, chọn vùng nhớ không lưu theo cấu hình CPU. IEC CTU CU/R/PV/Q và TON IN/PT/Q, nguồn 31932c6bc71b, trang PDF 1382-1383, 1393-1394.
- Chọn PT/PV theo README, bảo đảm reset và bão hòa theo IR, xác minh kiểu instance và chữ ký trong IDE. Danh sách mnemonic FX3U cần chuyển đổi phù hợp FX5U.

## CODESYS

- Dùng program.st hoặc program.plcopen.xml tham khảo; tạo tag I/O, task tuần hoàn, biến và instance không RETAIN/PERSISTENT. 63b123cc9026, trang PDF 39-41, mô tả CTU/TON IEC.
- Chữ ký CODESYS Standard theo quy tắc chuyển của thư viện: TON IN/PT, CTU CU/RESET/PV (WORD), Q. Xác minh thư viện Standard, bão hòa CV, thứ tự execution và import/build trên target.

## Nghiệm thu sa bàn

Đo thời gian phản hồi, kiểm tra trạng thái I/O, cạnh cảm biến, dừng ở mỗi bước, lỗi và reset, đếm bốn chu kỳ nghẽn và khóa Hand. Dừng khẩn và ngắt năng lượng độc lập logic PLC. Mức xác nhận software_checked.
