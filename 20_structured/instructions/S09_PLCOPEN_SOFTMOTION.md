# S09 · PLCopen Motion và CODESYS SoftMotion

Gói 3 thêm 40 bản ghi. 38 từ PLCopen Motion Part 1 v2.0 và 2 từ Part 4 v2.0. Cùng 7 mục đọc trạng thái của S08, nhóm Motion có 47 bản ghi. Tổng Giai đoạn 5.1 có 131 bản ghi, gồm 84 mục IEC/ST và 47 mục Motion.

| Phạm vi | Tài liệu và trang vật lý |
|---|---|
| Công suất, tìm gốc, dừng, chuyển động, profile và override | Part 1, `adac5d8d5f77`, trang 29–64 |
| Tham số, I/O, reset, cam số và trigger | Part 1, `adac5d8d5f77`, trang 66–87. Các mục đọc trạng thái trang 73–79 đã có từ S08. |
| Cam, ghép tỷ số, lệch pha và kết hợp hai master | Part 1, `adac5d8d5f77`, trang 90–105 |
| Chuyển trạng thái nhóm trục | Part 4, `a0b1e688e7c6`, trang 48–49 |

Các JSON ghi theo bảng chân của phiên bản nguồn, đánh dấu chân mở rộng E. Khung ST và sơ đồ hộp LD dùng tham số tượng trưng. Trường `Active` chỉ có trong hình `MC_HaltSuperimposed` trang 44 nên không được tự thêm vào chữ ký từ bảng chân.

### Đối chiếu SoftMotion

Hồ sơ đối chiếu ưu tiên tài liệu CODESYS `SM3_Basic 4.17.0.0`. Nếu dự án dùng bản khác, lấy declaration thật trong Library Manager làm căn cứ. [Danh mục SM3_Basic 4.17.0.0](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/fld-SM3_Basic.html)

| Khối | Điểm cần đối chiếu trước khi chuyển |
|---|---|
| MC_Power | PLCopen Part 1 dùng Enable để yêu cầu công suất. SoftMotion Enable cho phép FB xử lý còn bRegulatorOn và bDriveStart điều khiển tầng công suất và trạng thái quickstop. Status của SoftMotion báo trục sẵn sàng chạy. [MC_Power](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/AdministrativeConfiguration/MC_Power.html) |
| MC_Home | SoftMotion dùng AXIS_REF_SM3 và Position kiểu LREAL. Trình tự homing phụ thuộc drive và tham số trục. [MC_Home](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_Home.html) |
| MC_Stop / MC_Halt | Với MC_Stop, đạt tốc độ 0 đặt Done, và trục chỉ rời Stopping khi Done đúng và Execute thấp. MC_Halt có thể bị ghi đè bởi lệnh mới. Bảng chân SoftMotion MC_Halt 4.17 không liệt kê BufferMode/Active như bảng PLCopen. Deceleration/Jerk là LREAL. [MC_Stop](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_Stop.html), [MC_Halt](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_Halt.html) |
| MC_MoveAbsolute / Relative / Velocity | Kiểm tra AXIS_REF_SM3, tham số động học LREAL và ErrorID kiểu SMC_ERROR. Direction ở MoveAbsolute chọn đường cho trục modulo. Với MoveVelocity, InVelocity báo đạt vận tốc lần đầu. [MoveAbsolute](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_MoveAbsolute.html), [MoveRelative](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_MoveRelative.html), [MoveVelocity](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MC_MoveVelocity.html) |
| MoveContinuousAbsolute / Relative | Tên trong SM3_Basic có tiền tố SMC_. So sánh EndVelocity, chiều và điều kiện InEndVelocity theo phiên bản. [Danh mục SM3_Basic](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/fld-SM3_Basic.html) |
| MC_GearIn / GearOut | GearIn SoftMotion khai báo RatioDenominator kiểu UDINT thay cho UINT trong bảng PLCopen. Gọi FB của master trước GearIn. GearOut của SoftMotion có thể giữ vận tốc cuối khi không có lệnh kế tiếp. [GearIn](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_GearIn.html), [GearOut](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_GearOut.html) |
| MC_CamIn | Kiểm tra StartMode, chế độ bắt cam và kiểu chân CamTableID. SoftMotion dùng LREAL cho offset/scaling, yêu cầu hệ số khác 0 và gọi FB của master trước CamIn. [MC_CamIn](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_CamIn.html) |
| Phasing | CODESYS mô tả MC_Phasing có thể hủy chuyển động đang chạy của slave. PLCopen PhasingAbsolute/Relative chồng thay đổi pha lên chuyển động hiện tại. [MC_Phasing](https://content.helpme-codesys.com/en/libs/SM3_Basic/4.17.0.0/SM3_Basic/POUs/Movement/MasterSlave/MC_Phasing.html) |
| GroupEnable / GroupDisable | Hai bản ghi theo PLCopen Coordinated Motion Part 4 v2.0. Chưa xác nhận ánh xạ tương đương trong SM3_Basic 4.17.0.0. Tra thư viện điều khiển nhóm của dự án trước khi chuyển. |

Tài liệu giao diện SoftMotion yêu cầu gọi khối dùng `AXIS_REF_SM3` trong task bus của drive tương ứng. Cần đối chiếu task, trạng thái trục và cách xử lý Done, Busy, Error, CommandAborted trước khi dùng các ví dụ. [AXIS_REF_SM3](https://content.helpme-codesys.com/en/libs/SM3_Basic/Current/SM3_Basic/DriveInterface/AXIS_REF/AXIS_REF_SM3.html)

Kiểm tra gói S09 gồm schema, khóa duy nhất và trang/hash nguồn, cùng 4/40 mẫu đối chiếu ảnh PDF. Báo cáo mẫu ở `tracking/s09_review_sample.json`. Chưa chạy IDE hoặc PLC.
