(*
S7-1200 / CODESYS Standard. Mẫu: threshold_alarm_hysteresis
Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Giá trị INT kỹ thuật đã được chuyển đổi và Valid do tầng thu nhận xác nhận; chưa biết module/dải raw. Cold start ở dải giữa với Valid TRUE thì alarm FALSE. Đơn vị theo đề.
Nguồn PDF 1-based: 63b123cc9026 p.27-27, 63b123cc9026 p.28-28, 42ccf0ec3a21 p.100-102, 42ccf0ec3a21 p.489-489, 42ccf0ec3a21 p.507-510, 0c230f03bb59 p.98-98, 2858fe1bb0a9 p.268-269, 42ccf0ec3a21 p.90-93, 42ccf0ec3a21 p.44-46, 42ccf0ec3a21 p.95-105, 42ccf0ec3a21 p.119-121, 42ccf0ec3a21 p.133-134, 42ccf0ec3a21 p.141-141, 42ccf0ec3a21 p.151-151, 42ccf0ec3a21 p.827-827, 6ea6d6739f2f p.62-68, 6ea6d6739f2f p.129-131, 6ea6d6739f2f p.298-299
I/O: Distance INT input (D0), Valid BOOL input (X000), Alarm BOOL output (Y000)
Chưa build IDE hoặc chạy PLC thật.
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce12_distance_alarm_band
VAR
    Distance : INT := INT#0;
    Valid : BOOL := FALSE;
    Alarm : BOOL := FALSE;
END_VAR
Alarm := (NOT Valid OR (Distance >= INT#800) OR (Alarm AND (Distance > INT#750)));
END_PROGRAM
