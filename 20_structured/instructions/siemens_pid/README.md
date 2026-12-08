# Siemens PID trên S7-1200/S7-1500

Nguồn SIMATIC S7-1200/S7-1500 PID Control Function Manual (8a53125452ab). Trang dưới đây là thứ tự vật lý PDF, bắt đầu từ 1.

| Khối | Phạm vi mục | Trang trích | Bảng tham số | Compatibility |
|---|---|---|---|---|
| PID_Compact V2/V3 | 11.1, tr. 245–304 | 245–289 | 261–263 | 249 |
| PID_3Step V2 | 11.2, tr. 305–368 | 305–340 | 319–322 | 307 |
| PID_Temp | 11.3, tr. 369–430 | 369–430 | 383–386 | 370 |

- Bỏ PID_Compact V1 (11.1.5, tr. 290–304).
- Bỏ PID_3Step V1 (11.2.5, tr. 341–368).
- Chỉ tóm tắt static tag có ảnh hưởng đến cấu hình và hành vi. DisableHeating của PID_Temp V2 nằm trong bảng static tag (tr. 390).
- Bỏ quy trình commissioning và tuning qua TIA Portal UI. Các bản ghi vẫn tóm tắt các mode Pretuning và Fine tuning.
- PID basic functions và các hàm 11.5–11.12 thuộc gói sau.
- PID_Temp có cách mô tả khác nhau về Gain = 0 giữa bảng static tag và bảng Warning (tr. 410, 413, 427).
- PID_Compact mô tả riêng cách xử lý ManualValue lỗi ở tr. 278 trong khi mục ActivateRecoverMode tr. 280 ghi tag này không tác động trong Manual mode.
- Ví dụ được đối chiếu với manual, chưa biên dịch trong TIA Portal hoặc chạy trên PLC. Ví dụ SCL của PID_Compact diễn đạt lại Network 1 bằng các kết nối xác nhận được trong văn bản.
