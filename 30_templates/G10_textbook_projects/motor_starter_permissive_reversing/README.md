# Khởi động động cơ đảo chiều với chuỗi cho phép và cảnh báo

`motor_starter_permissive_reversing` · GĐ 6.10 · `core_scan_v1` · `software_checked`

## Dùng cho

Sa bàn động cơ ba pha có hai contactor đảo chiều. Dựa trên mẫu G01 `forward_reverse` và G09 `motor_dol_fault_hmi`, bổ sung chuỗi permissive, coast-down và cảnh báo trước khi cấp lệnh.

## Biến và ánh xạ FX3U + S7-1200

Tất cả địa chỉ là đề xuất. BOOL không lưu, TON instance riêng. X/Y dùng cơ số tám.

| Biến | FX3U | S7-1200 | Ý nghĩa |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Dừng khẩn khỏe |
| StopOK | X001 | I0.1 | Stop khỏe |
| OverloadOK | X002 | I0.2 | Quá tải khỏe |
| CBOK | X003 | I0.3 | Cầu dao đóng |
| FwdPB | X004 | I0.4 | Start thuận tại chỗ |
| RevPB | X005 | I0.5 | Start nghịch tại chỗ |
| ResetPB | X006 | I0.6 | Reset lỗi |
| RemoteSelect | X007 | I0.7 | Chọn HMI |
| FwdFeedback | X010 | I1.0 | Phản hồi contactor thuận |
| RevFeedback | X011 | I1.1 | Phản hồi contactor nghịch |
| HMI_Fwd | X012 | M10.0 | Xung thuận HMI |
| HMI_Rev | X013 | M10.1 | Xung nghịch HMI |
| HMI_Stop | X014 | M10.2 | Xung dừng HMI |
| KM_Fwd | Y000 | Q0.0 | Lệnh contactor thuận |
| KM_Rev | Y001 | Q0.1 | Lệnh contactor nghịch |
| Buzzer | Y002 | Q0.2 | Còi cảnh báo trước chạy |
| RunLamp | Y003 | Q0.3 | Đèn chạy xác nhận |
| StopLamp | Y004 | Q0.4 | Đèn contactor đã nhả |
| AlarmLamp | Y005 | Q0.5 | Đèn lỗi chốt |
| Released | M0 | M0.0 | Tất cả Start nhả |
| StartArmed | M1 | M0.1 | Đã quan sát nhả Start |
| SelectedFwd | M2 | M0.2 | Lệnh thuận theo quyền |
| SelectedRev | M3 | M0.3 | Lệnh nghịch theo quyền |
| FwdPulse | M4 | M0.4 | Cạnh lên thuận |
| RevPulse | M5 | M0.5 | Cạnh lên nghịch |
| ModeChanged | M6 | M0.6 | Đổi quyền |
| StopRequest | M7 | M0.7 | Yêu cầu dừng |
| Healthy | M8 | M1.0 | Bảo vệ khỏe |
| ResetAllowed | M9 | M1.1 | Cạnh Reset hợp lệ |
| Fault | M10 | M1.2 | Lỗi tự giữ |
| MasterEnable | M11 | M1.3 | Cho phép logic |
| FwdRequest | M12 | M1.4 | Tự giữ phiên thuận |
| RevRequest | M13 | M1.5 | Tự giữ phiên nghịch |
| CoastActive | M14 | M1.6 | Khóa chờ coast khi không cấp lệnh |
| Ready | M15 | M1.7 | Sẵn sàng nhận Start |
| PrevFwd | M16 | M2.0 | Nhớ lệnh thuận |
| PrevRev | M17 | M2.1 | Nhớ lệnh nghịch |
| PrevReset | M18 | M2.2 | Nhớ Reset |
| PrevMode | M19 | M2.3 | Nhớ quyền |
| IdleForStart | M20 | M2.4 | Phiên trước đã kết thúc và đủ coast |
| CoastTimer | T0 | DB instance riêng | Nghỉ liên tục 5 s |
| FwdPickup | T1 | DB instance riêng | Giám sát đóng thuận 1 s |
| RevPickup | T2 | DB instance riêng | Giám sát đóng nghịch 1 s |
| FwdDropout | T3 | DB instance riêng | Giám sát nhả thuận 1 s |
| RevDropout | T4 | DB instance riêng | Giám sát nhả nghịch 1 s |
| AlarmTimer | T5 | DB instance riêng | Cảnh báo trước chạy 3 s |

## Hoạt động

Khi cấp nguồn, nhả tất cả nút Start và chờ đủ 5 s với cả hai lệnh và phản hồi contactor OFF. Ready sáng khi đủ điều kiện. Chọn Local hoặc Remote, phát cạnh Start thuận hoặc nghịch. Hai lệnh Start đồng thời bị từ chối. Yêu cầu được tự giữ sau khi nhả nút. Còi bật 3 s, sau đó mới cấp contactor tương ứng. RunLamp báo lệnh và phản hồi cùng ON. StopLamp báo cả lệnh và phản hồi đã OFF, không xác nhận trục đã đứng yên.

Stop vật lý luôn ưu tiên; Stop HMI có hiệu lực ở Remote. Đổi quyền hoặc Reset hủy phiên đang chạy. Lệnh chiều ngược trong khi chạy không được xếp hàng. Muốn đổi chiều phải dừng, đợi cả hai phản hồi nhả và đủ 5 s, rồi phát cạnh Start mới. Nếu giữ nút qua thời gian chờ thì phải nhả và nhấn lại.

## Trình tự và trạng thái

| Rung | Chức năng |
|---|---|
| r01-r07 | Nhả Start, chọn quyền, cạnh Start, phát hiện đổi quyền |
| r08-r09 | Dừng ưu tiên và chuỗi bảo vệ |
| r10 | TON coast 5 s khi cả hai lệnh và phản hồi OFF |
| r11-r14 | Bốn TON giám sát đóng/nhả, mỗi chiều 1 s |
| r15-r17 | Reset hợp lệ, lỗi tự giữ, MasterEnable |
| r17a-r19 | Kiểm tra phiên trước đã kết thúc và tự giữ đúng một chiều |
| r20-r22 | TON cảnh báo 3 s, cấp contactor và khóa chéo |
| r23-r28 | Còi, đèn chạy/dừng/lỗi, trạng thái coast và Ready |
| r29-r32 | Nhớ cạnh và quyền cho scan sau |

Khi thiếu phản hồi sau 1 s cấp lệnh hoặc phản hồi còn ON sau 1 s cắt lệnh, Fault chốt và cắt cả hai tải. Hai phản hồi cùng ON hoặc mất E-stop/quá tải/CB chốt lỗi ngay. Reset cần cạnh lên, bảo vệ khỏe, StopOK, mọi Start nhả, cả lệnh scan trước và phản hồi đều OFF. Sau Reset vẫn cần lệnh Start mới và đủ coast.

## An toàn

Mẫu chỉ dùng học tập và sa bàn. Mạch cứng độc lập phải ngắt năng lượng điều khiển khi dừng khẩn hoặc bảo vệ tác động. Hai contactor đảo chiều phải có khóa liên động cơ khí và khóa điện bằng tiếp điểm phụ NC của contactor đối diện mắc nối tiếp mạch cuộn hút. Các tín hiệu OK và phản hồi PLC phục vụ giám sát; MasterEnable, thời gian coast và phần mềm khóa chéo không phải chức năng an toàn được chứng nhận. Chọn bảo vệ và thời gian dừng thực tế theo đánh giá rủi ro, đặc tính tải và thiết bị.

## Phần thiết kế thêm ngoài sách

Sách nêu nguyên lý contactor, bảo vệ, đảo chiều, permissive, tự giữ và cảnh báo trước chạy. Mẫu tự thiết kế các TON 5 s, 3 s và 1 s theo yêu cầu bài tập, chờ coast cả khi khởi động lạnh, giám sát cả đóng và nhả, lỗi tự giữ, điều kiện Reset, ưu tiên Stop, chọn quyền Local/Remote, chống lệnh đồng thời, chống tự chạy lại và các đèn trạng thái. IdleForStart được tính trước cập nhật phiên để không dùng lại thời gian cảnh báo từ phiên vừa hủy. Mẫu không gán các giá trị thời gian này cho giáo trình.

## Giả định

Chu kỳ kiểm thử lý tưởng 100 ms. TON bắt đầu từ scan nhận điều kiện TRUE; watchdog đọc lệnh scan trước, nên việc phản ánh thay đổi lệnh có độ trễ tối đa một scan trong mô hình. Coast tính khi cả lệnh và phản hồi đều OFF liên tục, không đo tốc độ thực. HMI phát xung ít nhất một scan, chỉ một nguồn Start được chọn. X012-X014 là đầu vào đại diện HMI trong IL sa bàn. Toàn bộ biến và timer không lưu qua cold start.

## Kiểm thử

Chạy từ gốc repo, với `P=30_templates/G10_textbook_projects/motor_starter_permissive_reversing` (thay P bằng đường dẫn thực trong lệnh):

| Lệnh | Kết quả thực tế |
|---|---|
| `python tools/ladder_ir.py validate P/program.ladder.json` | VALID |
| `python tools/ladder_ir.py export P/program.ladder.json --out P` | EXPORTED; chuẩn hóa LF và xuất lại, SHA-256 cả 4 file không đổi |
| `python tools/evaluate_templates.py --group G10_textbook_projects --only motor_starter_permissive_reversing --no-report` | 56 kiểm tra đạt, 1 mẫu |
| `python tools/plc_validate.py --template motor_starter_permissive_reversing` | ok true, 35/35 ca đạt |
| `python tools/plc_lint.py P/program.ladder.json` | 0 error, 0 warning, 8 info L011 |
| `python tools/mutate_templates.py --group G10_textbook_projects --only motor_starter_permissive_reversing --all --targets ".*"` | 63/70 đột biến bị phát hiện, 7 tương đương |

33 rung, 35 ca và 29 invariant. Kiểm tra chạy hai mô hình ST-subset và FX3U IL-subset ở chu kỳ 100 ms. Các info L011 là chủ đích: r05-r07 và r15 đọc bộ nhớ cạnh/quyền scan trước; r10-r15, r18-r21 đọc ảnh lệnh contactor trước khi cập nhật; r17a và r18 đọc phiên trước khi cập nhật yêu cầu.

Các đột biến tương đương được giữ tiếp điểm để thể hiện rõ permissive và khóa chéo. Lý do theo từng rung, trong trạng thái đạt được từ cold start và khi chỉ bỏ một tiếp điểm:

| Rung | Tiếp điểm bị bỏ | Lý do tương đương |
|---|---|---|
| r17 | Healthy | r16 chốt Fault ngay khi bất kỳ EStopOK, OverloadOK hoặc CBOK FALSE; r15 chỉ cho Reset khi Healthy TRUE. Vì vậy NOT Fault đã suy ra Healthy. |
| r18 | NOT RevRequest | r17a chỉ cho tạo phiên mới khi cả hai yêu cầu cũ OFF; nhánh tự giữ thuận chỉ tồn tại từ phiên thuận trước, khi đó phiên nghịch OFF. |
| r19 | NOT FwdRequest | r17a chặn phiên mới nếu đang có phiên cũ; nếu r18 vừa tạo phiên thuận thì SelectedRev OFF, nên không thể đồng thời có RevPulse. Phiên nghịch tự giữ cũng chặn r18 tạo phiên thuận. |
| r21 | NOT KM_Rev | r18 và r17a không cho tạo phiên thuận khi phiên nghịch còn hiệu lực hoặc coast chưa đủ; khi thuận tự giữ thì không có lệnh nghịch từ scan trước. |
| r22 | RevRequest | r20 chỉ có Q TRUE nếu một phiên còn hiệu lực; nếu phiên thuận thì r21 đã bật KM_Fwd, tiếp điểm NOT KM_Fwd chặn r22. Nếu cả hai phiên OFF thì Q FALSE. |
| r22 | NOT KM_Fwd | Hai yêu cầu loại trừ nhau, r21 chạy trước r22; RevRequest TRUE suy ra FwdRequest FALSE và KM_Fwd đã OFF. |
| r28 | StartArmed | Released TRUE là điều kiện của Ready; r02 đã đặt StartArmed TRUE trong chính scan đó. |

Mutation chỉ bỏ các tiếp điểm trong điều kiện action theo công cụ hiện có, không bao phủ đột biến cấu trúc hoặc preset timer. Các ca biên thời gian kiểm tra riêng TON 5 s, 3 s và 1 s.

## Nguồn

- `6a68d631c972` PLC Handbook, PDF 43-45: contactor, overload, reversing kit, permissive MOTOR_COASTING/MOTOR_STOP_BTN/REVERSE_ACTIVE/OVERLOAD_STATUS/CB_STATUS, tự giữ, E-stop và cảnh báo.
- `22256a8f4e25` Lessons In Industrial Instrumentation v2.33, PDF 747, 757-762, 767-773: mục 10.4, bảo vệ, bật/tắt, tự giữ, đảo chiều và điều khiển từ xa.
- `42ccf0ec3a21` PDF 90-103, 185-204; `31932c6bc71b` PDF 55-56, 138-139; `2858fe1bb0a9` PDF 81-91, 201-206; `63b123cc9026` PDF 40-41: vùng nhớ, tiếp điểm/coil và TON. Xem vendor_project.md.

## Giới hạn

Chưa xác nhận import/compile trong IDE, PLC thật, I/O, thời gian nhả contactor hoặc thời gian dừng cơ khí thực tế. Không có cảm biến tốc độ hay kiểm tra tính toàn vẹn của mạch an toàn.
