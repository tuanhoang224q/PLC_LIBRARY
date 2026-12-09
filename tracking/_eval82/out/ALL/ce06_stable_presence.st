(*
S7-1200 / CODESYS Standard. Mẫu: blink
Một task tuần hoàn; cold start không lưu, BOOL FALSE. I/O ký hiệu, ánh xạ FX3U chỉ minh họa; cần xác nhận CPU, module, đấu dây, thời gian scan và phản ứng mất điện trên máy thật.
StopOK/OverloadOK TRUE khi mạch khỏe; bảo vệ NC phần cứng và mạch an toàn độc lập theo đánh giá rủi ro. Logic chỉ cấp lệnh; chưa xác nhận trạng thái cơ khí an toàn.
Test scan 100 ms, thời điểm quan sát TRUE đầu là t=0; TON gọi mỗi scan. Cảnh báo cửa chỉ là giám sát, không dùng thay mạch bảo vệ cửa.
Nguồn PDF 1-based: 63b123cc9026 p.27-27, 63b123cc9026 p.40-41, 42ccf0ec3a21 p.96-101, 42ccf0ec3a21 p.103-103, 42ccf0ec3a21 p.90-93, 42ccf0ec3a21 p.44-46, 42ccf0ec3a21 p.95-105, 42ccf0ec3a21 p.119-121, 42ccf0ec3a21 p.133-134, 42ccf0ec3a21 p.141-141, 42ccf0ec3a21 p.151-151, 42ccf0ec3a21 p.827-827, 6ea6d6739f2f p.62-68, 6ea6d6739f2f p.129-131, 6ea6d6739f2f p.298-299
I/O: Present BOOL input (X000), Permit BOOL input (X001), Stable BOOL output (Y000), DelayTimer TON instance (T0)
Chưa build IDE hoặc chạy PLC thật.
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce06_stable_presence
VAR
    Present : BOOL := FALSE;
    Permit : BOOL := FALSE;
    Stable : BOOL := FALSE;
    DelayTimer : TON;
END_VAR
DelayTimer(IN := (Present AND Permit), PT := T#400ms);
Stable := DelayTimer.Q;
END_PROGRAM
