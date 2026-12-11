# Đề xuất sửa cold start — motor_start_stop

## Thay đổi

- Sao chép mẫu `30_templates/G01_basic/motor_start_stop` vào thư mục đề xuất này.
- Trong Ladder-IR, thêm `StartReleasedPrev` (BOOL, internal, FX3U M100, nonretentive, initial FALSE). Rung r1 cấp KM chỉ khi `StopOK AND OverloadOK AND ((StartPB AND StartReleasedPrev) OR KM)`. Rung r2 ghi `StartReleasedPrev := NOT StartPB`, sau r1 để lưu trạng thái nhả cho scan kế tiếp.
- Tạo đồng bộ `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` bằng `python tools/ladder_ir.py export` từ Ladder-IR đã sửa. Bổ sung ca cold start trong `testcases.json`; sửa ca quá tải cũ để bắt đầu với một scan StartPB=FALSE. Cập nhật README của bản sao.
- Hành vi: StartPB giữ TRUE từ scan đầu không đóng KM hoặc RunLamp. Phải nhả Start ít nhất một scan, sau đó nhấn lại. StopOK hoặc OverloadOK mất sẽ ngắt KM và không chạy lại khi vẫn giữ Start.

## Kết quả kiểm tra

Lệnh chạy thực tế từ thư mục gốc dự án:

`python tools/plc_validate.py tracking/proposals/coldstart/motor_start_stop/program.ladder.json --testcases tracking/proposals/coldstart/motor_start_stop/testcases.json`

- Exit code 0, `valid=true`, `ok=true`, `errors=[]`.
- 4/4 ca PASS, 0 FAIL, tổng 29 scan mô phỏng. Ca cold start 11 scan PASS, gồm Start TRUE ở scan đầu, giữ TRUE nhiều scan, nhả rồi nhấn, giữ Start qua Stop rồi khôi phục Stop.
- Lint: 0 error, 0 warning, 1 info `L011` ở r1. Việc đọc `StartReleasedPrev` trước khi ghi ở r2 là chủ đích để dùng giá trị từ scan trước.
- Bộ kiểm tra mô phỏng logic ST-subset và FX3U IL-subset; chưa import hoặc biên dịch trong IDE, chưa chạy PLC thật.

## Rủi ro còn lại

- Xác minh `M100` thuộc vùng không lưu khi cấp điện/chuyển RUN theo PLC FX3U và thông số dự án; nếu bit không reset khi khởi động, cơ chế chống tự chạy có thể sai.
- Kiểm tra hành vi output CPU khi STOP/RUN, startup scan và trạng thái nonretentive của `KM` trên thiết bị thật; mô hình `cold_nonretentive` không chứng minh hành vi warm restart hoặc I/O vật lý.
- Nút Stop NC, tiếp điểm bảo vệ quá tải, E-stop độc lập và mạch ngắt contactor cần được kiểm tra trên hệ thực theo S-01/S-02/S-07; bản mẫu chưa được phê duyệt để chạy máy.
