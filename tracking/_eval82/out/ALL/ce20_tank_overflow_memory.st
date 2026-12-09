(*
CODESYS / CODESYS Standard. Mẫu: latch_set_reset
Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Ack/ResetPB là lệnh mức theo đề; nếu giữ trong khi lỗi mất thì xóa. Với reset lỗi công nghiệp S-05 cần cạnh mới và xác nhận yêu cầu trước triển khai. Trip phần mềm không lưu qua cold start; bảo vệ độc lập nếu cần.
Nguồn PDF 1-based: 63b123cc9026 p.27-27, 42ccf0ec3a21 p.185-193, 42ccf0ec3a21 p.216-217, 42ccf0ec3a21 p.90-93, 42ccf0ec3a21 p.44-46, 42ccf0ec3a21 p.95-105, 42ccf0ec3a21 p.119-121, 42ccf0ec3a21 p.133-134, 42ccf0ec3a21 p.141-141, 42ccf0ec3a21 p.151-151, 42ccf0ec3a21 p.827-827, 6ea6d6739f2f p.62-68, 6ea6d6739f2f p.129-131, 6ea6d6739f2f p.298-299
I/O: HighHigh BOOL input (X000), Ack BOOL input (X001), OverflowLamp BOOL output (Y000)
Chưa build IDE hoặc chạy PLC thật.
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce20_tank_overflow_memory
VAR
    HighHigh : BOOL := FALSE;
    Ack : BOOL := FALSE;
    OverflowLamp : BOOL := FALSE;
END_VAR
OverflowLamp := (HighHigh OR (OverflowLamp AND NOT Ack));
END_PROGRAM
