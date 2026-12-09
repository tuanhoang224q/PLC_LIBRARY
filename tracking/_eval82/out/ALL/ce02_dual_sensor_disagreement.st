(*
CODESYS / CODESYS Standard. Mẫu: forward_reverse
Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Nguồn PDF 1-based: 63b123cc9026 p.27-27, 42ccf0ec3a21 p.185-193, 42ccf0ec3a21 p.96-101, 16bc81d5945a p.187-187, 9a2f5b0ba897 p.217-217, 22256a8f4e25 p.770-771, 42ccf0ec3a21 p.90-93, 42ccf0ec3a21 p.44-46, 42ccf0ec3a21 p.95-105, 42ccf0ec3a21 p.119-121, 42ccf0ec3a21 p.133-134, 42ccf0ec3a21 p.141-141, 42ccf0ec3a21 p.151-151, 42ccf0ec3a21 p.827-827, 6ea6d6739f2f p.62-68, 6ea6d6739f2f p.129-131, 6ea6d6739f2f p.298-299
I/O: A BOOL input (X000), B BOOL input (X001), Mismatch BOOL output (Y000)
Chưa build IDE hoặc chạy PLC thật.
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce02_dual_sensor_disagreement
VAR
    A : BOOL := FALSE;
    B : BOOL := FALSE;
    Mismatch : BOOL := FALSE;
END_VAR
Mismatch := ((A AND NOT B) OR (NOT A AND B));
END_PROGRAM
