# Siemens LAD mapping — TON không lưu, trễ 2 giây



Đây là mô tả network để dựng trong TIA Portal, không phải file import.

Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.

Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.



## r1

TON instance Delay: IN=Enable; PT=T#2000ms. Đọc Q ở network sau.

## r2

Điều kiện Delay.Q → coil normal Done.
