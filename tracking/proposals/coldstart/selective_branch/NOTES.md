# Cold-start proposal — selective_branch

## Thay đổi

- Sao chép mẫu gốc vào thư mục đề xuất này, giữ mẫu gốc để chờ phê duyệt.
- Thêm bit nội bộ không lưu Initialized (FX3U M19), mặc định FALSE. Rung r48 cuối chương trình SET bit này ở scan khởi tạo.
- Rung r1 chỉ tạo StartPulse khi Initialized AND StartPB AND NOT StartPrev. StartPrev vẫn cập nhật ở mỗi scan, nên StartPB giữ TRUE khi CPU vừa RUN không tạo lệnh chạy, kể cả các scan tiếp theo. Chỉ nhả rồi nhấn lại mới tạo cạnh lên.
- Xuất đồng bộ ST, Ladder-IR JSON, FX3U IL, PLCopen LD XML và mô tả Siemens LAD từ Ladder-IR đã sửa.
- Thêm ca kiểm tra StartPB=TRUE ngay scan đầu, tiếp tục giữ, nhả rồi nhấn lại. Chèn một scan đầu với StartPB=FALSE vào 17 ca vốn giả định nhấn Start ngay scan đầu. Tổng 20 ca.

## Kết quả kiểm

Lệnh đã chạy tại gốc repository:

```text
python tools/plc_validate.py tracking/proposals/coldstart/selective_branch/program.ladder.json --testcases tracking/proposals/coldstart/selective_branch/testcases.json
```

- Exit code 0. valid=true; ok=true; errors=0.
- Testcases: 20 passed, 0 failed, có ca cold-start 6 scans.
- Lint: 0 error, 1 warning L003 tại r48 và 8 info L011.
- Kiểm tra bổ sung: cả sáu tệp đã thay đổi so với mẫu gốc; ST/FX3U IL/XML/Siemens có Initialized, XML đọc được bằng ElementTree.

## Rủi ro và giới hạn

- L003 cảnh báo Initialized dùng SET một chiều, không RESET. Đây là chủ đích của bit khởi tạo một lần trong chu kỳ RUN. Phải bảo đảm M19/Initialized và bit bước không lưu qua STOP→RUN hoặc mất điện trên thiết bị đích.
- L011 do đọc trạng thái cuối scan trước, gồm Initialized, StartPrev, ResetPrev và các bit bước. Thứ tự này có chủ đích theo core_scan_v1.
- Validator chỉ kiểm chứng mô hình phần mềm ST-subset và FX3U IL-subset. Chưa import/compile trong GX Works, CODESYS hay TIA Portal, chưa thử PLC thật hoặc xác nhận cơ chế STOP→RUN/warm restart, trạng thái output khi CPU STOP và thiết bị thực.
- Yêu cầu S-07 phải xác nhận startup và chính sách I/O/retentive trên CPU đích; S-01, S-04, S-22 yêu cầu đánh giá mạch safety độc lập, khóa chéo cứng và trạng thái an toàn cơ cấu trước triển khai.
