(*
S7-1200 / CODESYS Standard. Mẫu: product_counter
Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
StartReleased lưu trạng thái đã nhả ở scan trước, mặc định FALSE khi cold start. Cạnh Start lúc bảo vệ mất bị bỏ qua; yêu cầu cạnh mới sau khi bảo vệ khỏe.
Nguồn PDF 1-based: 63b123cc9026 p.27-27, 42ccf0ec3a21 p.105-108, 42ccf0ec3a21 p.185-193, 42ccf0ec3a21 p.216-217, 31932c6bc71b p.1378-1378, 31932c6bc71b p.1382-1383, 2858fe1bb0a9 p.210-211, 42ccf0ec3a21 p.90-93, 42ccf0ec3a21 p.44-46, 42ccf0ec3a21 p.95-105, 42ccf0ec3a21 p.119-121, 42ccf0ec3a21 p.133-134, 42ccf0ec3a21 p.141-141, 42ccf0ec3a21 p.151-151, 42ccf0ec3a21 p.827-827, 6ea6d6739f2f p.62-68, 6ea6d6739f2f p.129-131, 6ea6d6739f2f p.298-299
I/O: StartPB BOOL input (X000), StopOK BOOL input (X001), OverloadOK BOOL input (X002), Motor BOOL output (Y000), StartReleased BOOL internal (M0)
Chưa build IDE hoặc chạy PLC thật.
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce24_motor_restart_inhibit
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    OverloadOK : BOOL := FALSE;
    Motor : BOOL := FALSE;
    StartReleased : BOOL := FALSE;
END_VAR
Motor := (StopOK AND OverloadOK AND (Motor OR (StartPB AND StartReleased)));
StartReleased := NOT StartPB;
END_PROGRAM
