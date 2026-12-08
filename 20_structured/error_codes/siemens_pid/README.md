# ErrorBits của Siemens PID

Nguồn 8a53125452ab. Mỗi dòng giá trị trong bảng ErrorBits có một bản ghi riêng theo khối. Dòng 0000_0000 nghĩa là không có lỗi và mang severity info.

| Khối | Số giá trị | Số mã lỗi | Trang bảng ErrorBits |
|---|---:|---:|---|
| PID_Compact | 16 | 15 | 277–279 |
| PID_3Step | 18 | 17 | 336–338 |
| PID_Temp | 23 | 22 | 422–424 |

ErrorBits có thể kết hợp nhiều bit. Warning là tag riêng và được tóm tắt trong các bản ghi instruction.

Với PID_Temp 0002_0000, bảng ErrorBits (tr. 424) nêu cả Config.Output.Heat.PidLowerLimit và Config.Output.Cool.PidUpperLimit. Bảng ActivateRecoverMode (tr. 426) chỉ nêu Config.Output.Heat.PidLowerLimit. Bản ghi giữ cả hai trích dẫn.
