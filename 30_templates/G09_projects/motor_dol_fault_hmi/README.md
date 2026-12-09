# Khởi động trực tiếp động cơ ba pha, lỗi và HMI

`motor_dol_fault_hmi` · GĐ 6.9 · `analog_v1` · `software_checked`

## Dùng cho

Sa bàn DOL một contactor, điều khiển tại chỗ hoặc HMI, giám sát phản hồi và bảo vệ. Dựa trên mẫu `pump_duty_standby`, `step_sequence`, `start_count_maintenance` và mô tả dự án `Project_03_Motor_Control` (MIT).

## Biến và ánh xạ

| Biến | FX3U | S7-1200 | Ý nghĩa |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Dừng khẩn khỏe |
| StopOK | X001 | I0.1 | Stop khỏe |
| StartPB | X002 | I0.2 | Start tại chỗ |
| ResetPB | X003 | I0.3 | Reset lỗi |
| RemoteSelect | X004 | I0.4 | Chọn Remote |
| OverloadOK | X005 | I0.5 | Quá tải khỏe |
| KM_Feedback | X006 | I0.6 | Tiếp điểm phụ KM |
| HighTemp | X007 | I1.1 | Quá nhiệt |
| HMI_Start | X010 | M1.2 | Xung Start HMI |
| HMI_Stop | X011 | M1.3 | Xung Stop HMI |
| KM_Cmd | Y000 | Q0.0 | Lệnh contactor |
| RunLamp | Y003 | Q0.3 | Đèn xanh |
| StopLamp | Y004 | Q0.4 | Đèn đỏ |
| AlarmLamp | Y005 | Q0.5 | Đèn vàng |
| MasterEnable | M0 | M0.0 | Cho phép logic |
| FaultOverload | M1 | M0.1 | Lỗi quá tải |
| FaultTemp | M2 | M0.2 | Lỗi nhiệt |
| FaultFeedback | M3 | M0.3 | Lỗi phản hồi |
| Fault | M4 | M0.4 | Tổng lỗi |
| RunRequest | M5 | M0.5 | Yêu cầu chạy |
| Remote | M6 | M0.6 | Quyền Remote |
| FaultEStop | M7 | M0.7 | Lỗi dừng khẩn |
| Ready | M8 | M2.0 | Sẵn sàng |
| Running | M9 | M2.1 | Lệnh và phản hồi cùng ON |
| StartArmed | M10 | M2.2 | Đã quan sát nhả Start |
| LocalRise | M11 | M2.3 | Cạnh Start tại chỗ |
| RemoteRise | M12 | M2.4 | Cạnh Start HMI |
| ResetRise | M13 | M2.5 | Cạnh Reset |
| ModeChanged | M14 | M2.6 | Đổi chế độ |
| StopRequest | M15 | M2.7 | Yêu cầu dừng |
| ResetAllowed | M16 | M3.0 | Reset hợp lệ |
| NewStart | M17 | M3.1 | Cạnh cấp lệnh |
| PrevLocal | M18 | M3.2 | Nhớ Start tại chỗ |
| PrevHMI | M19 | M3.3 | Nhớ Start HMI |
| PrevReset | M20 | M3.4 | Nhớ Reset |
| PrevMode | M21 | M3.5 | Nhớ chế độ |
| StartCount | D0 | MW12 | INT đếm lần cấp lệnh |
| PickupTimer | T0 | instance TON riêng | Giám sát đóng 1 s |
| DropoutTimer | T1 | instance TON riêng | Giám sát nhả 1 s |

X010/X011 là đầu vào mô phỏng trên sa bàn. Khi kết nối HMI thật, chuyển sang bit lệnh riêng theo hướng dẫn vendor; các địa chỉ nội bổ sung S7 là đề xuất, kiểm tra không trùng trong project đích.

## Hoạt động và trình tự

- Sau cấp nguồn lạnh, phải có ít nhất một scan cả hai Start OFF. Khi khỏe, không có lỗi, không có lệnh dừng và KM đã nhả, Ready ON.
- Local nhận cạnh StartPB; Remote nhận cạnh HMI_Start. HMI_Stop chỉ có quyền Remote. StopOK mất luôn dừng. Đổi chế độ hủy chạy và bỏ qua xung Start cùng scan. Nhả Start rồi phát cạnh mới để chạy lại.
- RunRequest giữ bằng lệnh KM trước đó. Hai TON độc lập theo dõi yêu cầu chạy và phản hồi không khớp. Khi yêu cầu chạy ON nhưng phản hồi OFF hoặc yêu cầu OFF nhưng phản hồi ON liên tục 1 s, chốt FaultFeedback và cắt KM ngay scan phát hiện.
- Lỗi dừng khẩn, quá tải, nhiệt và phản hồi tự giữ. Reset cạnh lên chỉ hợp lệ khi các bảo vệ khỏe, hai Start OFF, lệnh KM trước đó OFF và phản hồi OFF. Giữ Reset cấm chạy; lỗi xuất hiện sau cạnh Reset cần một cạnh Reset mới.
- Running và đèn xanh chỉ ON khi có lệnh và phản hồi. Đèn đỏ ON khi cả hai OFF. Đèn vàng sáng liên tục khi Fault. HMI đọc Ready, Running, Fault, Remote; StartCount tăng trên cạnh lệnh KM, bão hòa 99.

## An toàn

MCR trong mẫu chỉ là cho phép logic. Dừng khẩn, bảo vệ quá tải và ngắt năng lượng phải có mạch cứng độc lập phù hợp đánh giá rủi ro; PLC thường và phản hồi KM không tạo chức năng an toàn được chứng nhận. Stop ưu tiên Start. Không tự chạy lại sau mất nguồn, dừng hoặc reset bằng nút Start giữ. Lỗi không được xóa khi contactor còn phản hồi đóng.

## Khác bản gốc

- Chọn DOL một contactor theo yêu cầu, bỏ trình tự sao-tam giác trong bản in.
- Thay giám sát đóng 500 ms bằng hai chiều 1 s; reset có điều kiện thay vì xóa lỗi phản hồi vô điều kiện.
- Quyền Local/Remote, xung HMI, dừng ưu tiên, chống khởi động lại và xử lý đổi quyền được quy định rõ.
- Giữ bảo vệ nhiệt và các đèn chính; đèn vàng sáng giữ. Bổ sung HMI_Stop, Ready/Running và bộ đếm theo cạnh lệnh; tài liệu nguồn mô tả đếm nhưng bản in không triển khai đầy đủ.

## Giả định

Tín hiệu EStopOK, StopOK, OverloadOK TRUE khi khỏe; HighTemp TRUE khi lỗi. HMI giữ xung đủ để PLC nhận được ít nhất một scan và nhả trước lần lệnh tiếp theo. Không dùng bit ghi trực tiếp vào coil KM hay bit trạng thái. Mọi biến và bộ đếm không lưu qua cold start. Bộ đếm là số lần cấp lệnh, kể cả lần contactor không đóng; không chặn tần suất. Mô hình test scan 100 ms, TON tính từ scan đầu tiên IN TRUE; giám sát nhả sau cắt do timeout đóng có thể bắt đầu ở scan kế tiếp. Thời gian thực phụ thuộc chu kỳ PLC và trễ I/O.

## Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python tools/evaluate_templates.py --group G09_projects --only motor_dol_fault_hmi --no-report` | 45 kiểm tra đạt (18 ca) |
| `python tools/plc_validate.py --template motor_dol_fault_hmi` | ok |
| `python tools/plc_lint.py 30_templates/G09_projects/motor_dol_fault_hmi/program.ladder.json` | 0 error, 0 warning |
| `python tools/mutate_templates.py --group G09_projects --only motor_dol_fault_hmi --all --targets ".*"` | 28/34 |

Ca 18 (thêm ở bước rà soát S43) bắt hai đột biến trước đó lọt: bỏ FaultTemp khỏi Fault ở r15 (AlarmLamp không sáng khi quá nhiệt) và bỏ EStopOK khỏi ResetAllowed ở r07 (Reset xoá FaultEStop một scan khi E-Stop chưa phục hồi). Sáu đột biến còn lại tương đương. Bốn cái đầu là bỏ /FaultEStop, /FaultOverload, /FaultTemp, /FaultFeedback ở r11: KM_Cmd vẫn bị MasterEnable chặn ở r18 trong cùng scan. Cái thứ năm là bỏ MasterEnable ở r17: RunRequest đã bị chặn bởi mọi bit lỗi. Cái thứ sáu là bỏ /KM_Cmd ở r07: KM_Cmd TRUE nghĩa là không có lỗi chốt, ResetPB đồng thời hạ RunRequest. Các chặn trùng này được giữ có chủ ý để rung dễ đọc.

## Nguồn

- `aa1f01fc1069`, trang PDF 1-2, dự án nguồn MIT.
- `42ccf0ec3a21`, trang 90-103, 185-204, 273-276, 656-657, 867: FX3U.
- `31932c6bc71b`, trang 55-56, 138-139, 200-201, 218-219: FX5.
- `2858fe1bb0a9`, trang 81-91, 201-206, 214, 219-220: S7-1200.
- `63b123cc9026`, trang 40-41: TON IEC.

## Giới hạn

Mẫu kiểm tra bằng phần mềm, chưa biên dịch trong IDE hãng hoặc chạy PLC thật. Phải xác minh địa chỉ, cực tính, thời gian phản hồi, cấu hình không lưu và mạch cứng trước khi dùng trên sa bàn.
