(*
S7-1200 / CODESYS Standard. Mẫu: motor_start_stop
Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
TestRun là lệnh giữ mức theo đề; kiểm tra đánh giá rủi ro chế độ Test và mạch bảo vệ trước chạy thật.
Nguồn PDF 1-based: 63b123cc9026 p.27-27, 42ccf0ec3a21 p.185-193, 42ccf0ec3a21 p.90-93, 42ccf0ec3a21 p.44-46, 42ccf0ec3a21 p.95-105, 42ccf0ec3a21 p.119-121, 42ccf0ec3a21 p.133-134, 42ccf0ec3a21 p.141-141, 42ccf0ec3a21 p.151-151, 42ccf0ec3a21 p.827-827, 6ea6d6739f2f p.62-68, 6ea6d6739f2f p.129-131, 6ea6d6739f2f p.298-299
I/O: TestPB BOOL input (X000), TestMode BOOL input (X001), SumpOK BOOL input (X002), DriveOK BOOL input (X003), StopOK BOOL input (X004), TestRun BOOL output (Y000)
Chưa build IDE hoặc chạy PLC thật.
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce30_pump_test_permissive
VAR
    TestPB : BOOL := FALSE;
    TestMode : BOOL := FALSE;
    SumpOK : BOOL := FALSE;
    DriveOK : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    TestRun : BOOL := FALSE;
END_VAR
TestRun := (TestPB AND TestMode AND SumpOK AND DriveOK AND StopOK);
END_PROGRAM
