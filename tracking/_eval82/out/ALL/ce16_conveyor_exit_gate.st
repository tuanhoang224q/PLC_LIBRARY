(*
FX3U / CODESYS Standard. Mẫu: jog_run
Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Demand là yêu cầu mức liên tục theo đề; phục hồi permissive sẽ chạy lại nếu Demand còn TRUE. Chỉ sử dụng khi đánh giá rủi ro cho phép.
Nguồn PDF 1-based: 63b123cc9026 p.27-27, 42ccf0ec3a21 p.185-193, 42ccf0ec3a21 p.90-93, 42ccf0ec3a21 p.44-46, 42ccf0ec3a21 p.95-105, 42ccf0ec3a21 p.119-121, 42ccf0ec3a21 p.133-134, 42ccf0ec3a21 p.141-141, 42ccf0ec3a21 p.151-151, 42ccf0ec3a21 p.827-827, 6ea6d6739f2f p.62-68, 6ea6d6739f2f p.129-131, 6ea6d6739f2f p.298-299
I/O: Demand BOOL input (X000), ExitBlocked BOOL input (X001), StopOK BOOL input (X002), Conveyor BOOL output (Y000)
Chưa build IDE hoặc chạy PLC thật.
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce16_conveyor_exit_gate
VAR
    Demand : BOOL := FALSE;
    ExitBlocked : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    Conveyor : BOOL := FALSE;
END_VAR
Conveyor := (Demand AND NOT ExitBlocked AND StopOK);
END_PROGRAM
